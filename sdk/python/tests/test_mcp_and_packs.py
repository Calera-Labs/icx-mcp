"""Unit tests for CaleraICXMCPServer and PatentSec/MedCodeSec client namespaces."""

import json
import unittest
from calera_agent_memory import CaleraICXMCPServer, CaleraMemoryClient


class TestPyPIICXMCPAndPacks(unittest.TestCase):
    def test_mcp_zero_key_initialize_and_tools_list(self) -> None:
        srv = CaleraICXMCPServer(api_key="")
        init = srv.handle_request({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
        self.assertEqual(init["result"]["serverInfo"]["name"], "calera-agent-memory-mcp")
        tl = srv.handle_request({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        names = [t["name"] for t in tl["result"]["tools"]]
        self.assertIn("patent_deadline", names)
        self.assertIn("medcode_audit", names)
        self.assertIn("icx_claim_free_account", names)

    def test_mcp_medcode_blocks_phi_client_side(self) -> None:
        called = False

        def fake_post(url, body, headers):
            nonlocal called
            called = True
            return 200, "{}"

        srv = CaleraICXMCPServer(api_key="", post_fn=fake_post)
        res = srv.handle_request(
            {
                "jsonrpc": "2.0",
                "id": 3,
                "method": "tools/call",
                "params": {"name": "medcode_audit", "arguments": {"codes": ["123-45-6789", "I42.0"]}},
            }
        )
        self.assertFalse(called)
        self.assertTrue(res["result"]["isError"])
        self.assertIn("phi_blocked_client_side", res["result"]["content"][0]["text"])

    def test_mcp_authenticated_proxy_uses_single_license_key_and_handles_402(self) -> None:
        seen = {}

        def fake_post(url, body, headers):
            seen["url"] = url
            seen["headers"] = headers
            return 402, json.dumps({"error": "quota"})

        srv = CaleraICXMCPServer(api_key="clabs_live_pypi_test", post_fn=fake_post)
        res = srv.handle_request(
            {
                "jsonrpc": "2.0",
                "id": 4,
                "method": "tools/call",
                "params": {"name": "icx_remember", "arguments": {"text": "test"}},
            }
        )
        self.assertEqual(seen["headers"]["X-License-Key"], "clabs_live_pypi_test")
        self.assertNotIn("Authorization", seen["headers"])
        self.assertTrue(res["result"]["isError"])
        self.assertIn("dashboard.caleralabs.com/dashboard?domain=icx&upgrade=builder", res["result"]["content"][0]["text"])

    def test_client_medcodesec_blocks_phi_locally(self) -> None:
        client = CaleraMemoryClient(api_key="")
        res = client.medcodesec.audit(["patient@clinic.org", "I42.0"])
        self.assertEqual(res["status"], "ERROR")
        self.assertIn("phi_blocked_client_side", res["error"])


if __name__ == "__main__":
    unittest.main()
