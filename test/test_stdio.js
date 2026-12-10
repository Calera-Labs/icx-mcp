#!/usr/bin/env node

/**
 * Test Suite for @calera/icx-mcp stdio JSON-RPC interface, Zero-Key Signup Gate,
 * Notification Silence, PHI Firewall, and Automatic ~/.calera/icx.env Persistence
 */

import { spawn } from 'node:child_process';
import path from 'node:path';
import fs from 'node:fs';
import os from 'node:os';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { resolveICXConfig, persistICXKey, detectPHI, handleMCPPayload } from '../index.js';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const SERVER_PATH = path.join(__dirname, '..', 'index.js');

const TEST_CONFIG_DIR = fs.mkdtempSync(path.join(os.tmpdir(), 'calera-icx-mcp-test-'));
process.env.CALERA_CONFIG_DIR = TEST_CONFIG_DIR;
process.chdir(TEST_CONFIG_DIR);
const CALERA_ENV_FILE = path.join(TEST_CONFIG_DIR, 'icx.env');

console.log('Testing @calera/icx-mcp stdio JSON-RPC interface, Zero-Key Gate & Auto-Save...\n');

// Clean process env vars
for (const k of ['ICX_API_KEY', 'ICX_LICENSE_KEY', 'CALERA_API_KEY', 'X_LICENSE_KEY', 'SPACE_ID', 'ICX_SPACE_ID']) {
  delete process.env[k];
}

// -----------------------------------------------------------------------------
// Phase 1: Unit Test resolveICXConfig, Placeholder Rejection & Auto-Save
// -----------------------------------------------------------------------------
console.log('--- Phase 1: Unit Test resolveICXConfig & Auto-Save ---');

// 1.1 Clean zero-key default must NOT inject clabs_live_pilot_review
const emptyCfg = resolveICXConfig();
if (emptyCfg.licenseKey !== '') {
  throw new Error(`Test 1.1 Failed: expected empty licenseKey in zero-key mode, got '${emptyCfg.licenseKey}'`);
}
if (emptyCfg.spaceId !== 'default') {
  throw new Error(`Test 1.1 Failed: expected default spaceId in zero-key mode, got '${emptyCfg.spaceId}'`);
}
console.log('✓ Test 1.1 Passed: Zero-key mode never injects hardcoded clabs_live_pilot_review fallback');

// 1.2 Legacy placeholder key in env or file is rejected as unauthenticated
process.env.ICX_API_KEY = 'clabs_live_pilot_review';
if (resolveICXConfig().licenseKey !== '') {
  throw new Error('Test 1.2 Failed: clabs_live_pilot_review must be rejected');
}
delete process.env.ICX_API_KEY;
console.log('✓ Test 1.2 Passed: Legacy placeholder keys are treated as unauthenticated');

// 1.3 persistICXKey writes 0600 ~/.calera/icx.env and resolveICXConfig picks it up
const testKey = 'clabs_live_agent_1234567890abcdef12345678';
const expectedSpace = 'space_' + crypto.createHash('sha256').update(testKey).digest('hex').slice(0, 12);
const saved = persistICXKey(testKey);
if (!saved || !fs.existsSync(CALERA_ENV_FILE)) {
  throw new Error('Test 1.3 Failed: persistICXKey did not create icx.env');
}
const mode = fs.statSync(CALERA_ENV_FILE).mode & 0o777;
if (mode !== 0o600) {
  throw new Error(`Test 1.3 Failed: expected file mode 0600, got 0${mode.toString(8)}`);
}
const loadedCfg = resolveICXConfig();
if (loadedCfg.licenseKey !== testKey || loadedCfg.spaceId !== expectedSpace) {
  throw new Error(`Test 1.3 Failed: expected ${testKey}/${expectedSpace}, got ${loadedCfg.licenseKey}/${loadedCfg.spaceId}`);
}
console.log(`✓ Test 1.3 Passed: persistICXKey writes 0600 config & derives ${expectedSpace}`);

// 1.4 Explicit env var override
process.env.ICX_API_KEY = 'clabs_override_key_9999999999999999';
if (resolveICXConfig().licenseKey !== 'clabs_override_key_9999999999999999') {
  throw new Error('Test 1.4 Failed: process env var override failed');
}
delete process.env.ICX_API_KEY;
fs.rmSync(CALERA_ENV_FILE, { force: true });
console.log('✓ Test 1.4 Passed: Process environment variables override icx.env');

// 1.5 PHI guard + Notification silence + Zero-key memory gate
if (!detectPHI(['123-45-6789', 'I42.0'])) {
  throw new Error('Test 1.5 Failed: detectPHI missed SSN');
}
const notifRes = await handleMCPPayload({ jsonrpc: '2.0', method: 'notifications/initialized' });
if (notifRes !== null) {
  throw new Error('Test 1.5 Failed: notifications/initialized must return null (no stdout frame)');
}
const gateRes = await handleMCPPayload({
  jsonrpc: '2.0',
  id: 99,
  method: 'tools/call',
  params: { name: 'icx_remember', arguments: { text: 'secret note' } },
});
if (!gateRes.result?.isError || !gateRes.result?.content?.[0]?.text?.includes('tool_requires_icx_api_key')) {
  throw new Error(`Test 1.5 Failed: expected tool_requires_icx_api_key error, got ${JSON.stringify(gateRes)}`);
}
console.log('✓ Test 1.5 Passed: Client-side PHI guard, silent notifications, and zero-key signup gate verified');

// -----------------------------------------------------------------------------
// Phase 2: stdio JSON-RPC Sub-Process Test
// -----------------------------------------------------------------------------
console.log('\n--- Phase 2: stdio JSON-RPC Sub-Process Test ---');

const proc = spawn('node', [SERVER_PATH], {
  stdio: ['pipe', 'pipe', 'inherit'],
  env: { ...process.env, CALERA_CONFIG_DIR: TEST_CONFIG_DIR },
});

let messageId = 1;
const pendingRequests = new Map();
let lineBuffer = '';

proc.stdout.on('data', (data) => {
  lineBuffer += data.toString('utf8');
  const lines = lineBuffer.split('\n');
  lineBuffer = lines.pop();

  for (const line of lines) {
    if (!line.trim()) continue;
    const resp = JSON.parse(line);
    if (resp.id && pendingRequests.has(resp.id)) {
      const resolve = pendingRequests.get(resp.id);
      pendingRequests.delete(resp.id);
      resolve(resp);
    } else if (resp.id === null) {
      throw new Error(`Unexpected null-id error frame on stdout: ${line}`);
    }
  }
});

function sendRequest(method, params = {}) {
  const id = messageId++;
  return new Promise((resolve) => {
    pendingRequests.set(id, resolve);
    proc.stdin.write(JSON.stringify({ jsonrpc: '2.0', id, method, params }) + '\n');
  });
}

async function runStdioTests() {
  try {
    const initResp = await sendRequest('initialize');
    if (!initResp.result?.protocolVersion || !initResp.result?.instructions?.includes('zero-key')) {
      throw new Error(`Unexpected initialize response: ${JSON.stringify(initResp)}`);
    }
    // Send notifications/initialized (no id) and verify next request still succeeds cleanly
    proc.stdin.write(JSON.stringify({ jsonrpc: '2.0', method: 'notifications/initialized' }) + '\n');
    const pingResp = await sendRequest('ping');
    if (!pingResp.result) {
      throw new Error(`Ping after notification failed: ${JSON.stringify(pingResp)}`);
    }
    console.log('✓ Test 2.1 Passed: MCP Initialize + notifications/initialized + ping handshake clean');
    console.log('\n🎉 ALL ICX-MCP CONFIG, ZERO-KEY SIGNUP GATE & BRIDGE TESTS PASSED CLEANLY!\n');
    proc.kill();
    fs.rmSync(TEST_CONFIG_DIR, { recursive: true, force: true });
    process.exit(0);
  } catch (err) {
    console.error('\n❌ Test Failure:', err.message);
    proc.kill();
    fs.rmSync(TEST_CONFIG_DIR, { recursive: true, force: true });
    process.exit(1);
  }
}

runStdioTests();
