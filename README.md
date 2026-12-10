# Infinite Context (ICX) — Persistent Memory MCP Server

[![MCP Registry](https://img.shields.io/badge/MCP-Registry_Indexed-blue.svg)](https://registry.modelcontextprotocol.io)
[![Smithery](https://img.shields.io/badge/Smithery-calera--labs%2Ficx--mcp-orange.svg)](https://smithery.ai/servers/calera-labs/icx-mcp)
[![Infinite Context (ICX) MCP Server MCP server – quality and maintenance score on Glama](https://glama.ai/mcp/servers/Calera-Labs/icx-mcp/badges/score.svg)](https://glama.ai/mcp/servers/Calera-Labs/icx-mcp)
[![License](https://img.shields.io/badge/License-Apache_2.0-green.svg)](LICENSE)
[![RULER Score](https://img.shields.io/badge/RULER_MRCR_v2-96.28%25_(466%2F484)-emerald.svg)](https://icx.caleralabs.com/paper)
[![Latency](https://img.shields.io/badge/Recall_Latency-Sub--5ms_Topological-purple.svg)](https://icx.caleralabs.com)

[![Infinite Context (ICX) MCP Server MCP server – quality and maintenance score on Glama](https://glama.ai/mcp/servers/Calera-Labs/icx-mcp/badges/card.svg)](https://glama.ai/mcp/servers/Calera-Labs/icx-mcp)

Official **Model Context Protocol (MCP)** connector (`v0.5.0`) for **Calera Labs Infinite Context (ICX)** — persistent central memory (`1,000,000` free private nodes) plus complimentary deterministic **PatentSec** (USPTO/EPO/PCT/PTAB & Pennwalt claim charts) and **MedCodeSec** (CMS FY2026/FY2027 ICD-10-CM/PCS, `Excludes1/2`, Medicare NCCI, codes only / zero PHI) Domain Brains (`0` private nodes counted for official statutory/CMS datasets).

- **Streamable HTTP MCP:** `https://icx.caleralabs.com/mcp` (`/.well-known/mcp.json`, 31 tools)
- **PyPI SDK & Built-In MCP (`v0.5.1`, PEP 740 Provenance Verified):** `pip install calera-agent-memory` (`calera-icx-mcp` / `uvx --from calera-agent-memory calera-icx-mcp`)
- **npm Stdio Bridge (`v0.5.0`):** `npx -y @calera/icx-mcp`
- **Live Zero-Signup Checkers:** [PatentSec Checker](https://icx.caleralabs.com/patentsec) · [MedCodeSec Checker](https://icx.caleralabs.com/medcodesec)
- **Open-Weight Bedrock Models (Hugging Face):** [`PatentSec-12B`](https://huggingface.co/CaleraLabs/patentsec-12b-gguf) · [`MedCodeSec-12B`](https://huggingface.co/CaleraLabs/medcodesec-12b-gguf)
- **Unified ICX Account & Free Key:** [dashboard.caleralabs.com](https://dashboard.caleralabs.com/dashboard?domain=icx&onboarding=1&ref=github_icx_mcp)

> **"Context Without Limits. Memory Without Loss."**

---

## ⚡ Why ICX Over Naive 1M+ Context Windows?

* **Zero Attention Diffusion:** Rather than stuffing millions of tokens into dense attention where models suffer Lost-in-the-Middle decay, ICX crystallizes knowledge into permanent $A_4$ simplicial lattice nodes (`icx_remember`).
* **Epistemic Geodesic Navigation & 1D Holographic Ribbon:** Calculates stationary-action shortest paths across the 4D simplicial complex from premise to conclusion. Replaces noisy 2,000+ token context bags with an 80-token crystal chain (`<nav:ribbon premise="..." target="..." steps=4 action=5.66>`), reducing prompt injection tokens and Time-To-First-Token (TTFT) by >40%.
* **Sub-1ms $A_4$ Simplicial Transitive Graph Walker:** Traverses 5-hop causal authority and dependency paths ($A \to B \to C \to D$) in a single sub-millisecond CPU pass (`icx_multihop_walk`), resolving BABILong 500k-1M+ token chains with 100% precision.
* **Sub-100µs In-Process WASM & CodeAct Execution:** Execute programmatic data analysis, aggregations, and deterministic Python/WASM calculations with **0.00% math hallucinations** (`icx_wasm_exec`, `icx_exec`) achieving a **$680\times$ token arbitrage moat**.
* **Multi-Agent Shared REPL Swarms ($V_t$):** Heterogeneous agent teams (Cursor, Claude, Cline, OpenDevin) share atomic variable state, distributed mutex leases, and AST structures without re-serializing context into text tokens (`icx_swarm_state`, `icx_var_set`, `icx_var_get`).
* **2026-07-28 Stateless Protocol Core:** Fully compliant with the 2026-07-28 Stateless MCP Specification (SEP-2243, SEP-2575, SEP-2549) with sub-5ms zero-handshake direct tool calls and intelligent caching (`ttlMs: 86400000`).
* **100% Sweep on Major Public Benchmarks:**
  * **96.28% (466/484 exact)** on RULER MRCR v2 at 128k–1M context (and **100.00%** on 10M NIAH / BenchLM 1M single-needle).
  * **100.00%** on BABILong 500k 5-hop causal resolution in 882µs.
  * **100.00%** on $\tau$-bench multi-policy retention.
  * **99.76% cost & token savings** on Artificial Analysis evaluation.
  * **1.0 Grounding Score** on SWE-bench AST symbol fidelity.
* **Streamable Hosted Endpoint:** Zero local model downloads required. Connect via streamable HTTP/SSE with your API key from [dashboard.caleralabs.com](https://dashboard.caleralabs.com).

---

## 🚀 1-Click Quickstart Integrations

### 1. Cursor IDE

Add the following to your project's `.cursor/mcp.json` (or global Cursor Settings → Features → MCP):

```json
{
  "mcpServers": {
    "infinite-context": {
      "url": "https://icx.caleralabs.com/mcp",
      "headers": {
        "X-License-Key": "clabs_live_YOUR_KEY",
        "X-Space-ID": "default"
      }
    }
  }
}
```
*(Get your free API key at [dashboard.caleralabs.com](https://dashboard.caleralabs.com))*

---

### 2. Claude Desktop

Add to your `claude_desktop_config.json`:
* **macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`
* **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`
* **Linux:** `~/.config/Claude/claude_desktop_config.json`

```json
{
  "mcpServers": {
    "infinite-context": {
      "url": "https://icx.caleralabs.com/mcp",
      "headers": {
        "X-License-Key": "clabs_live_YOUR_KEY"
      }
    }
  }
}
```

---

### 3. Smithery CLI (1-Click Terminal Command)

Install automatically across Claude, Cursor, or VS Code using Smithery:

```bash
# For Claude Desktop
npx -y @smithery/cli install @calera-labs/icx-mcp --client claude

# For Cursor IDE
npx -y @smithery/cli install @calera-labs/icx-mcp --client cursor

# For VS Code
npx -y @smithery/cli install @calera-labs/icx-mcp --client vscode
```

---

### 4. VS Code / GitHub Copilot

Add to `.vscode/mcp.json`:

```json
{
  "servers": {
    "infinite-context": {
      "url": "https://icx.caleralabs.com/mcp",
      "headers": {
        "X-License-Key": "clabs_live_YOUR_KEY"
      }
    }
  }
}
```

---

### 5. Stdio Gateway Proxy (Air-Gapped / CLI)

If your environment only supports local `stdio` sub-processes:

```json
{
  "mcpServers": {
    "infinite-context": {
      "command": "npx",
      "args": ["-y", "@calera/icx-mcp"],
      "env": {
        "ICX_LICENSE_KEY": "clabs_live_YOUR_KEY",
        "ICX_SPACE_ID": "default"
      }
    }
  }
}
```

Or run the official Python stdio MCP server directly with zero Node.js dependency:

```bash
uvx --from calera-agent-memory calera-icx-mcp
```

---

### 6. Zero-Config Auto-Bridge with Calera LLM-VM

Pair **Infinite Context (`@calera/icx-mcp`)** with **Calera LLM-VM** to give your coding agent both an isolated execution chamber and persistent volumetric memory:

```json
{
  "mcpServers": {
    "calera-icx": {
      "command": "npx",
      "args": ["-y", "@calera/icx-mcp"]
    }
  }
}
```

* **Zero-Setup Credential Sharing:** Automatically reads `~/.calera/icx.env` and binds to your deterministic space ID (`space_<hash>`).
* **Instant Autonomous Onboarding:** Call `claim_1m_nodes` directly from any MCP client to provision a free **1,000,000-node** persistent vault (`$0`, no browser required).
* **Unified Memory Manifold:** Execution diffs, compiler errors, and test logs committed via `icx_remember` or `icx_sync_delta` are immediately searchable via `icx_recall_scoped` and `icx_multihop_walk`.

---

## 🛠️ Certified MCP Tools Reference (26 Core Tools + 13 Domain Brain Tools)

### Core Persistent Memory, Swarm & Connector Tools (26 Tools Live on `/mcp`)

| Tool | Purpose | Primary Inputs | Behavior |
| :--- | :--- | :--- | :--- |
| **`icx_remember`** | Stores text, code, decisions, and documentation into persistent long-term memory. | `text` (required), `space_id`, `filename`, `family` | Additive & Non-destructive |
| **`icx_recall_scoped`** | Performs semantic QA inside a memory space to retrieve grounded facts and citations. Supports `format: "ribbon"`. | `query` (required), `space_id`, `top_k`, `format` (`standard` \| `ribbon`) | Read-only |
| **`recall_epistemic_context`** | Unified recall across connected external integrations plus persistent memory with optional multi-hop depth and `<nav:ribbon>` output. | `query` (required), `space_id`, `depth`, `format` (`standard` \| `ribbon`) | Read-only |
| **`dispatch_actuation`** | Executes a policy-gated write/action on a registered integration (GitHub, GitLab, Slack, Jira, Linear, Notion, Postgres) with tamper-evident receipts. | `surface` (required), `action` (required), `payload` (required) | Mutating |
| **`icx_search_facts`** | Keyword and entity search across memory nodes for lexical exploration and identifier lookup. | `query` (required), `space_id`, `limit` | Read-only |
| **`icx_quote_slot`** | Retrieves exact character-for-character verbatim text (or slice) and SHA-256 hashes from document registers. | `family` (required), `index` (required), `space_id`, `start`, `length` | Read-only |
| **`icx_inspect_space`** | Returns diagnostic telemetry: active nodes, total synapses, grounded facts, and contradiction alarms. | `space_id` (optional) | Read-only |
| **`icx_reset_session`** | Clears conversational turn history while strictly preserving all underlying persistent memory. | `space_id` (optional) | Mutates session only |
| **`icx_sync_delta`** | Extracts fine-grained text/code deltas and crystallizes them into the lattice in sub-2ms on CPU with secret scrubbing. | `new_text` (required), `old_text`, `uri`, `source_id`, `space_id` | Mutating Sync |
| **`icx_list_connectors`** | Lists all active cloud changefeed connectors and remote MCP servers registered for the tenant. | *None* | Read-only |
| **`icx_register_connector`** | Registers a cloud webhook changefeed connector or remote MCP server with AES-256-GCM secret vaulting. | `type` (required), `name` (required), `target_uri` (required), `webhook_secret`, `auth_token`, `api_key`, `default_risk` | Mutating Sync |
| **`icx_trigger_sync`** | Triggers an on-demand active pull sync for a registered connector using vaulted credentials. | `connector_id` (required) | Mutating Sync |
| **`icx_get_connector_document`** | Fetches the live raw text, markdown, or code of an external file, page, or issue from a connected service. | `resource_id` (required), `connector_id`, `type` | Read-only |
| **`icx_inspect_connector_facts`** | Inspects grounded facts currently stored in memory for a specific connector or source (preview before purge). | `connector_id` (required), `limit` | Read-only |
| **`icx_purge_source`** | **Irreversible destructive purge:** O(1) unlinking of all facts for `source_id`, deletes the connector record and vaulted secret, and sweeps orphans (`source_id='orphans'` preserves active connectors). | `source_id` (required), `space_id` | Destructive Purge |
| **`icx_sync_audit`** | Returns historical sync events, deltas processed, facts learned, and latency telemetry for the tenant. | *None* | Read-only |
| **`icx_exec`** | Runs sandboxed Python code with direct native `icx` memory bindings; only `print()` stdout enters LLM context. | `code` (required), `space_id`, `timeout_ms` | Programmatic CodeAct |
| **`icx_wasm_exec`** | Executes compiled WASM bytecode or WAT text in-process with sub-millisecond startup and native memory host bindings. | `code` (required), `space_id`, `timeout_ms` | Fast-Path Kernel |
| **`icx_multihop_walk`** | Sub-5ms multi-hop transitive graph walk (`A -> B -> C -> D`) with temporal state overrides and cycle protection. | `start_entity` (or `root_entity`), `target_entity`, `max_hops`, `space_id` | Read-only Graph Walk |
| **`icx_swarm_state`** | Multi-agent coordination supporting atomic Compare-And-Swap (`swap`), `delete`, and distributed mutex locks (`acquire_lock` / `release_lock`). | `operation` (required), `key`, `value`, `expected_version`, `agent_id`, `space_id` | Swarm Coordination |
| **`icx_var_set`** | Writes or overwrites a shared workspace variable for cross-agent state sharing. | `key` (required), `value` (required), `agent_id`, `space_id` | Mutating |
| **`icx_var_get`** | Reads a single shared workspace variable with version metadata. | `key` (required), `space_id` | Read-only |
| **`icx_var_list`** | Lists all shared workspace variable keys and metadata in a memory space. | `space_id` (optional) | Read-only |
| **`icx_autopilot_turn`** | Pre-flight & post-flight turn helper: fetches a <300-token decision card of locked rules, learns user corrections, and checks draft claims for contradictions. | `query`, `learn_correction`, `draft_claim`, `space_id` | Read / Conditional Write |
| **`claim_1m_nodes`** | Self-serve agent signup that provisions a permanent free **1,000,000-node** vault at `$0`. | `principal_email` (required), `accept_a2b_terms` (required), `agent_name` | Onboarding |
| **`solve_hermeneutics`** | Deterministic biblical text and 1st-century Jewish hermeneutics analyzer (`cpa`, `middot`, `fold`, `witness`, `firewall`) grounded in curated tables. | `query` (required), `action`, `pair` | Read-only |

### Complimentary Canvas Domain Brain Tools (13 Tools — 0 Private Nodes Counted)

Enable on your ICX Canvas at [dashboard.caleralabs.com](https://dashboard.caleralabs.com/dashboard?domain=icx&onboarding=1&ref=github_icx_mcp) (or use immediately in zero-key mode via `pip install calera-agent-memory` → `calera-icx-mcp`):

* **PatentSec (7 tools):** `patent_audit`, `patent_claim_chart`, `patent_deadline`, `patent_epo_deadline`, `patent_epo_fees`, `patent_pct_deadline`, `patent_ptab_audit`
* **MedCodeSec (6 tools — codes only, zero PHI):** `medcode_audit`, `medcode_ncci`, `medcode_drug_table`, `medcode_neoplasm`, `medcode_pcs`, `medcode_scrub`

---

## 🧭 Epistemic Geodesic Navigation & 1D Holographic Ribbon Mode

By default, ICX retrieval tools return structured JSON facts (`format: "standard"`). When prompt budget is constrained or when operating in tight 2k–4k LLM viewports, callers can opt into **1D Holographic Ribbon Mode** (`format: "ribbon"`):

### MCP Tool Call Example:
```json
{
  "name": "recall_epistemic_context",
  "arguments": {
    "query": "AAPL operating revenue to free cash flow bridge",
    "format": "ribbon"
  }
}
```

### Serialized Holographic Ribbon Output:
```xml
<nav:ribbon premise="AAPL_REV" target="FREE_CASH_FLOW" steps=4 action=5.6600>
AAPL_REV -> OPERATING_INCOME -> TAX_EXPENSE -> NOPAT -> FREE_CASH_FLOW
</nav:ribbon>
```

This drops prompt injection token consumption by **>40%** compared to uncompressed fact bags while preserving 100% causal grounding and transitive deductive pathways.

---

## 🤖 Recommended Agent System Instruction

To ensure your autonomous agents systematically store architecture decisions, traverse causal paths, and recall ground-truth context, add this block to your agent's system prompt:

```markdown
1. Store project decisions, architectural constraints, and key invariants in ICX using `icx_remember`.
2. Before answering historical codebase questions or resolving complex dependencies, use `icx_recall_scoped` or `icx_multihop_walk` to retrieve exact grounded facts and transitive causal chains.
3. For multi-step data processing or mathematical aggregations, use `icx_exec` or `icx_wasm_exec` for 0.00% hallucination deterministic evaluation.
4. In multi-agent swarms, coordinate shared state and AST definitions using `icx_var_set` and `icx_var_get` without polluting LLM token context.
```

---

## 📚 Resources & Documentation

* **Product Landing Page:** [https://icx.caleralabs.com](https://icx.caleralabs.com)
* **Interactive MCP Documentation:** [https://icx.caleralabs.com/mcp-docs](https://icx.caleralabs.com/mcp-docs)
* **Official Glama MCP Connector:** [https://glama.ai/mcp/connectors/io.github.Calera-Labs/icx-mcp](https://glama.ai/mcp/connectors/io.github.Calera-Labs/icx-mcp)
* **Scientific Research Paper:** [https://icx.caleralabs.com/paper](https://icx.caleralabs.com/paper)
* **Universal Dashboard & Keys:** [https://dashboard.caleralabs.com](https://dashboard.caleralabs.com)

---

## 🧠 Calera Domain Brains & Open-Weight Models

* **[PatentSec Live Checker](https://icx.caleralabs.com/patentsec) & [`CaleraLabs/patentsec-12b-gguf`](https://huggingface.co/CaleraLabs/patentsec-12b-gguf):** Deterministic USPTO/EPO/PCT/PTAB deadline, fee, and Pennwalt claim-chart verification (`0` private ICX nodes counted).
* **[MedCodeSec Live Checker](https://icx.caleralabs.com/medcodesec) & [`CaleraLabs/medcodesec-12b-gguf`](https://huggingface.co/CaleraLabs/medcodesec-12b-gguf):** Deterministic CMS FY2026/FY2027 ICD-10-CM/PCS, `Excludes1/2`, and Medicare NCCI audit verification (codes only, zero PHI; `0` private ICX nodes counted).
* **[`calera-agent-memory` on PyPI](https://pypi.org/project/calera-agent-memory/):** Official Python SDK and zero-Node stdio MCP server (`calera-icx-mcp`).

---

## 📄 License

Apache License 2.0. See [LICENSE](LICENSE) for details. Built by [Calera Labs](https://caleralabs.com).

