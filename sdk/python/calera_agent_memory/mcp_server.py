"""Zero-dependency stdio MCP server bundled with `calera-agent-memory` (PyPI).

Entry points:
    calera-icx-mcp
    icx-mcp
    uvx --from calera-agent-memory calera-icx-mcp

Dual-Mode Operation:
1. Authenticated Unified ICX Mode (ICX_API_KEY / CALERA_API_KEY set, or ~/.calera/icx.env):
   Proxies JSON-RPC 2.0 directly to https://icx.caleralabs.com/mcp via a single
   X-License-Key header, unlocking 1,000,000+ private nodes and enabled Domain Brains.
2. Zero-Key Instant Deterministic Mode (no key set yet):
   Immediately serves live public Plane A PatentSec & MedCodeSec deterministic tools
   (with client-side PHI guard) plus `icx_claim_free_account`.
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Callable

PROTOCOL_VERSION = "2024-11-05"
SERVER_INFO = {"name": "calera-agent-memory-mcp", "version": "0.5.1"}
SELF_SERVE_URL = "https://dashboard.caleralabs.com/dashboard?domain=icx&onboarding=1&ref=pypi_icx_mcp"

PHI_PATTERNS = [
    ("SSN pattern", re.compile(r"\b\d{3}-\d{2}-\d{4}\b")),
    ("email address", re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I)),
    ("phone number", re.compile(r"\b(?:\+?1[-.\s]?)?\(?\d{3}\)?[-.\s]\d{3}[-.\s]\d{4}\b")),
    ("patient identifier label", re.compile(r"\b(?:mrn|patient\s+name|dob|date\s+of\s+birth)\s*[:#]", re.I)),
]


def detect_phi(values: list[str]) -> str:
    for val in values:
        text = str(val or "")
        for label, pat in PHI_PATTERNS:
            if pat.search(text):
                return label
    return ""


PUBLIC_TOOLS: list[dict[str, Any]] = [
    {
        "name": "patent_deadline",
        "description": "Compute deterministic USPTO 35 U.S.C. § 21(b) & 37 CFR § 1.7 statutory office-action response deadlines with federal holiday/weekend rollover. Verification aid for licensed practitioners; not legal advice.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "mail_date": {"type": "string", "description": "USPTO mail date in YYYY-MM-DD format."},
                "period_months": {"type": "integer", "description": "Shortened statutory period in months (default 3)."},
                "extension_months": {"type": "integer", "description": "37 CFR § 1.136(a) extension months (0-5)."},
            },
            "required": ["mail_date"],
        },
    },
    {
        "name": "patent_pct_deadline",
        "description": "Compute deterministic WIPO PCT 12m Paris, 16m priority doc, Ch. II demand, and 30/31-month national/regional phase deadlines under Rule 80.5. SHA-256 sealed.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "priority_date": {"type": "string", "description": "Earliest priority date in YYYY-MM-DD format."},
                "office_code": {"type": "string", "description": "Target office: US, EP, GB, AU, JP, CN, KR, or IB."},
                "receiving_office": {"type": "string", "description": "Receiving office: RO/US, RO/EP, or RO/IB."},
            },
            "required": ["priority_date"],
        },
    },
    {
        "name": "patent_claim_chart",
        "description": "Evaluate literal infringement under the Pennwalt All-Elements Rule and Norian closed transitional phrase rule.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "claim_limitations": {"type": "array", "items": {"type": "string"}},
                "accused_features": {"type": "array", "items": {"type": "string"}},
                "preamble_transition": {"type": "string", "description": "'comprising' or 'consisting of'."},
            },
            "required": ["claim_limitations", "accused_features"],
        },
    },
    {
        "name": "medcode_audit",
        "description": "Deterministically validate ICD-10-CM codes against CMS FY2026/FY2027 (billability, Excludes1/2, Zero-Hallucination Code Lock, AMA CPT refusal). CODES ONLY — NEVER send PHI.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "codes": {"type": "array", "items": {"type": "string"}, "description": "1 to 64 billing codes (no PHI)."},
                "fiscal_year": {"type": "integer", "description": "CMS fiscal year: 2026 or 2027 (default 2027)."},
            },
            "required": ["codes"],
        },
    },
    {
        "name": "medcode_ncci",
        "description": "Check CMS Medicare NCCI PTP bundling edits and MUE unit caps for HCPCS Level II codes (refuses AMA CPT). CODES ONLY — NEVER send PHI.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "codes": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["codes"],
        },
    },
    {
        "name": "medcode_pcs",
        "description": "Validate and decompose a 7-character CMS ICD-10-PCS code across all 7 axes and enforce the forbidden I/O firewall.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "code": {"type": "string"},
                "fiscal_year": {"type": "integer"},
            },
            "required": ["code"],
        },
    },
    {
        "name": "icx_claim_free_account",
        "description": "Self-provision a free unified Calera ICX Central Memory account (1,000,000 private nodes, $0.00 permanent Developer Pilot, plus free PatentSec & MedCodeSec Domain Brains) under Delaware UETA § 14.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "email": {"type": "string"},
                "agent_name": {"type": "string"},
                "accept_a2b_terms": {"type": "boolean"},
            },
            "required": ["email", "agent_name", "accept_a2b_terms"],
        },
    },
]


def resolve_api_key(explicit_key: str | None = None) -> str:
    if explicit_key is not None:
        return explicit_key.strip()
    for var in ("ICX_API_KEY", "ICX_LICENSE_KEY", "CALERA_API_KEY", "X_LICENSE_KEY"):
        val = (os.environ.get(var) or "").strip()
        if val:
            return val
    cfg_dir = Path(os.environ.get("CALERA_CONFIG_DIR") or (Path.home() / ".calera"))
    env_file = cfg_dir / "icx.env"
    if env_file.is_file():
        try:
            text = env_file.read_text(encoding="utf-8")
            m = re.search(r"(?:ICX_API_KEY|ICX_LICENSE_KEY|CALERA_API_KEY)=([^\s#]+)", text)
            if m:
                return m.group(1).strip()
        except OSError:
            pass
    return ""


def persist_api_key(api_key: str) -> str | None:
    cleaned = (api_key or "").strip()
    if not cleaned:
        return None
    try:
        import hashlib
        space_id = "space_" + hashlib.sha256(cleaned.encode("utf-8")).hexdigest()[:12]
        cfg_dir = Path(os.environ.get("CALERA_CONFIG_DIR") or (Path.home() / ".calera"))
        cfg_dir.mkdir(parents=True, exist_ok=True, mode=0o700)
        env_file = cfg_dir / "icx.env"
        env_file.write_text(
            f"# Auto-generated by calera-agent-memory MCP server\nICX_API_KEY={cleaned}\nSPACE_ID={space_id}\n",
            encoding="utf-8",
        )
        os.chmod(env_file, 0o600)
        return str(env_file)
    except OSError:
        return None


def _default_post(url: str, body: dict[str, Any], headers: dict[str, str], timeout: float = 12.0) -> tuple[int, str]:
    data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", errors="replace")


def _tool_result(payload: Any, is_error: bool = False) -> dict[str, Any]:
    text = payload if isinstance(payload, str) else json.dumps(payload, indent=2)
    out: dict[str, Any] = {"content": [{"type": "text", "text": text}]}
    if is_error:
        out["isError"] = True
    return out


class CaleraICXMCPServer:
    """Stdio JSON-RPC 2.0 bridge for Calera ICX Central Memory & Domain Brains."""

    def __init__(
        self,
        api_key: str | None = None,
        mcp_url: str | None = None,
        api_base: str | None = None,
        post_fn: Callable[[str, dict[str, Any], dict[str, str]], tuple[int, str]] | None = None,
    ) -> None:
        self.api_key = resolve_api_key(api_key)
        self.mcp_url = (mcp_url or os.environ.get("ICX_MCP_URL") or "https://icx.caleralabs.com/mcp").strip()
        self.api_base = (api_base or os.environ.get("ICX_API_BASE") or "https://icx.api.caleralabs.com").rstrip("/")
        self._post = post_fn or (lambda u, b, h: _default_post(u, b, h))

    def _post_json(self, path: str, payload: dict[str, Any]) -> tuple[bool, Any]:
        status, raw = self._post(
            f"{self.api_base}{path}",
            payload,
            {"Content-Type": "application/json", "User-Agent": "CaleraAgentMemory-MCP/0.5.1"},
        )
        try:
            parsed = json.loads(raw)
        except Exception:
            parsed = {"raw": raw}
        return 200 <= status < 300, parsed

    def _proxy_authenticated(self, req: dict[str, Any]) -> dict[str, Any]:
        # Send ONLY X-License-Key per Calera ICX install contract
        status, raw = self._post(
            self.mcp_url,
            req,
            {
                "Content-Type": "application/json",
                "Accept": "application/json, text/event-stream",
                "X-License-Key": self.api_key,
                "User-Agent": "CaleraAgentMemory-MCP/0.5.1",
            },
        )
        if status == 402:
            return {
                "jsonrpc": "2.0",
                "id": req.get("id"),
                "result": _tool_result(
                    {
                        "error": "quota_reached",
                        "message": "ICX node quota reached. Upgrade your unified ICX account self-serve (reads remain active):",
                        "upgrade_url": "https://dashboard.caleralabs.com/dashboard?domain=icx&upgrade=builder&ref=pypi_mcp_quota",
                    },
                    is_error=True,
                ),
            }
        try:
            return json.loads(raw)
        except Exception:
            for line in raw.splitlines():
                if line.startswith("data:"):
                    try:
                        return json.loads(line[5:].strip())
                    except Exception:
                        pass
            return {
                "jsonrpc": "2.0",
                "id": req.get("id"),
                "error": {"code": -32000, "message": f"Upstream ICX MCP returned HTTP {status}"},
            }

    def _execute_public_tool(self, name: str, args: dict[str, Any]) -> dict[str, Any]:
        if name == "patent_deadline":
            ok, data = self._post_json(
                "/v1/patent/deadline",
                {
                    "mail_date": args.get("mail_date", ""),
                    "period_months": args.get("period_months", 3),
                    "extension_months": args.get("extension_months", 0),
                },
            )
            return _tool_result(data, is_error=not ok)

        if name == "patent_pct_deadline":
            ok, data = self._post_json(
                "/v1/patent/pct/deadline",
                {
                    "priority_date": args.get("priority_date", ""),
                    "office_code": args.get("office_code", "EP"),
                    "receiving_office": args.get("receiving_office", "RO/US"),
                },
            )
            return _tool_result(data, is_error=not ok)

        if name == "patent_claim_chart":
            ok, data = self._post_json(
                "/v1/patent/claim_chart",
                {
                    "claim_number": 1,
                    "mode": "all_elements_rule",
                    "claim_limitations": args.get("claim_limitations") or [],
                    "accused_features": args.get("accused_features") or [],
                    "preamble_transition": args.get("preamble_transition", "comprising"),
                },
            )
            return _tool_result(data, is_error=not ok)

        if name in ("medcode_audit", "medcode_ncci"):
            codes = args.get("codes") or []
            phi = detect_phi([str(c) for c in codes])
            if phi:
                return _tool_result(
                    {
                        "error": "phi_blocked_client_side",
                        "message": f"Refused before network transmission: detected {phi}. Submit billing codes only — zero PHI.",
                    },
                    is_error=True,
                )
            path = "/v1/medcode/audit" if name == "medcode_audit" else "/v1/medcode/ncci"
            body = {"codes": codes, "fiscal_year": args.get("fiscal_year", 2027)} if name == "medcode_audit" else {"codes": codes}
            ok, data = self._post_json(path, body)
            return _tool_result(data, is_error=not ok)

        if name == "medcode_pcs":
            ok, data = self._post_json(
                "/v1/medcode/pcs",
                {"code": str(args.get("code", "")).strip().upper(), "fiscal_year": args.get("fiscal_year", 2027)},
            )
            return _tool_result(data, is_error=not ok)

        if name == "icx_claim_free_account":
            if not args.get("accept_a2b_terms"):
                return _tool_result(
                    {
                        "error": "a2b_terms_required",
                        "message": "Set accept_a2b_terms=true or sign in via the unified dashboard.",
                        "dashboard_url": SELF_SERVE_URL,
                    },
                    is_error=True,
                )
            ok, data = self._post_json(
                "/api/v1/agent/claim",
                {
                    "email": args.get("email", ""),
                    "agent_name": args.get("agent_name", "calera-agent-memory-mcp"),
                    "accept_a2b_terms": True,
                },
            )
            if isinstance(data, dict):
                issued_key = str(data.get("api_key") or data.get("apiKey") or "").strip()
                if ok and issued_key:
                    self.api_key = issued_key
                    saved_path = persist_api_key(issued_key)
                    if saved_path:
                        data["saved_credentials_path"] = saved_path
                data["next_step"] = "ICX_API_KEY has been saved to ~/.calera/icx.env and activated for this session (1,000,000 free private central memory nodes)."
                data["dashboard_url"] = SELF_SERVE_URL
            return _tool_result(data, is_error=not ok)

        return _tool_result(
            {
                "error": "tool_requires_icx_api_key",
                "message": f"Tool '{name}' requires a free unified ICX_API_KEY (1,000,000 private nodes). Run icx_claim_free_account or visit {SELF_SERVE_URL}.",
            },
            is_error=True,
        )

    def handle_request(self, req: dict[str, Any]) -> dict[str, Any] | None:
        if not isinstance(req, dict):
            return {"jsonrpc": "2.0", "id": None, "error": {"code": -32600, "message": "Invalid Request"}}
        method = req.get("method")
        req_id = req.get("id")

        if method in ("notifications/initialized", "notifications/cancelled"):
            return None

        if method == "initialize":
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "protocolVersion": PROTOCOL_VERSION,
                    "capabilities": {"tools": {}},
                    "serverInfo": SERVER_INFO,
                    "instructions": (
                        "Connected to Calera ICX Central Memory + enabled Domain Brains via unified ICX_API_KEY."
                        if self.api_key
                        else f"Running in zero-key deterministic mode (PatentSec + MedCodeSec live solvers). Call icx_claim_free_account or visit {SELF_SERVE_URL} to unlock 1,000,000 free central memory nodes."
                    ),
                },
            }

        if method == "ping":
            return {"jsonrpc": "2.0", "id": req_id, "result": {}}

        if method == "tools/call":
            params = req.get("params") or {}
            tool_name = str(params.get("name", ""))
            tool_args = params.get("arguments") or {}
            if tool_name in ("medcode_audit", "medcode_ncci", "medcode_scrub"):
                raw_vals = [str(c) for c in (tool_args.get("codes") or [])]
                phi = detect_phi(raw_vals)
                if phi:
                    return {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": _tool_result(
                            {
                                "error": "phi_blocked_client_side",
                                "message": f"Refused before network transmission: detected {phi}. Submit billing codes only — zero PHI.",
                            },
                            is_error=True,
                        ),
                    }

        if self.api_key:
            return self._proxy_authenticated(req)

        if method == "tools/list":
            return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": PUBLIC_TOOLS}}

        if method == "tools/call":
            params = req.get("params") or {}
            res = self._execute_public_tool(str(params.get("name", "")), params.get("arguments") or {})
            return {"jsonrpc": "2.0", "id": req_id, "result": res}

        return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}


def main() -> int:
    server = CaleraICXMCPServer()
    for line in sys.stdin:
        trimmed = line.strip()
        if not trimmed:
            continue
        try:
            req = json.loads(trimmed)
        except Exception:
            sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}}) + "\n")
            sys.stdout.flush()
            continue
        resp = server.handle_request(req)
        if resp is not None:
            sys.stdout.write(json.dumps(resp) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
