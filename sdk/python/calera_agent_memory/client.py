"""Client library for interacting with Calera ICX Epistemic Memory."""

import json
import os
import urllib.request
import urllib.error
from typing import Optional, Dict, Any, List


class LatticeAPI:
    """Namespace for 4D topological memory lattice operations."""

    def __init__(self, client: "CaleraMemoryClient"):
        self._client = client

    def recall(
        self,
        query: str,
        max_depth: int = 2,
        space_id: Optional[str] = None,
        target_domain: str = "general",
    ) -> Dict[str, Any]:
        """Perform sub-5ms simplicial lattice recall with mathematical boundary refusal (∂² = 0)."""
        return self._client.query(
            query=query,
            max_depth=max_depth,
            vault_id=space_id,
            target_domain=target_domain,
        )

    def store(
        self,
        concept: str,
        association: str,
        space_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Store structured facts or decisions into the persistent 4D topological lattice."""
        return self._client.store(
            concept=concept,
            association=association,
            vault_id=space_id,
        )

    def walk(
        self,
        start_node: str,
        target_node: Optional[str] = None,
        max_hops: int = 5,
        space_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Simplicial transitive lattice walk over associative concept manifolds."""
        payload = {
            "vaultId": space_id or self._client.vault_id or "default_vault",
            "startNode": start_node,
            "targetNode": target_node,
            "maxHops": max_hops,
        }
        return self._client._request("/api/v1/lattice/walk", payload)


class SpacesAPI:
    """Namespace for isolated memory space lifecycle management."""

    def __init__(self, client: "CaleraMemoryClient"):
        self._client = client

    def create(
        self,
        name: str,
        description: str = "",
    ) -> Dict[str, Any]:
        """Create or bind to an isolated, encrypted memory space."""
        payload = {
            "name": name,
            "space_id": name,
            "description": description,
        }
        res = self._client._request("/v1/memory/spaces", payload)
        if isinstance(res, dict) and "space_id" in res:
            self._client.vault_id = res["space_id"]
        elif isinstance(res, dict) and "id" in res:
            self._client.vault_id = res["id"]
        else:
            self._client.vault_id = name
        return res if isinstance(res, dict) else {"space_id": name, "status": "CREATED"}

    def list(self) -> Dict[str, Any]:
        """List active memory spaces for the authenticated tenant."""
        return self._client._request("/v1/memory/spaces", {})


class CaleraMemoryClient:
    """Client for the Calera ICX 4D Topological Memory Substrate."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        vault_id: Optional[str] = None,
        base_url: str = "https://icx.api.caleralabs.com",
        timeout: float = 10.0,
    ):
        self.api_key = api_key or os.environ.get("CALERA_API_KEY") or os.environ.get("ICX_API_KEY")
        self.vault_id = vault_id or os.environ.get("CALERA_VAULT_ID") or os.environ.get("ICX_SPACE_ID")
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.lattice = LatticeAPI(self)
        self.spaces = SpacesAPI(self)
        self.patentsec = PatentSecAPI(self)
        self.medcodesec = MedCodeSecAPI(self)
        self.packs = DomainPacksAPI(self)

    def _request(self, path: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Perform a JSON HTTP POST request with proper authentication."""
        url = f"{self.base_url}{path}"
        data = json.dumps(payload).encode("utf-8")
        headers = {
            "Content-Type": "application/json",
            "User-Agent": "CaleraAgentMemory-Python/0.5.2",
        }
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"

        req = urllib.request.Request(url, data=data, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as response:
                body = response.read().decode("utf-8")
                return json.loads(body)
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", errors="replace")
            try:
                err_json = json.loads(err_body)
                return {"status": "ERROR", "code": e.code, "error": err_json.get("error", str(e))}
            except Exception:
                return {"status": "ERROR", "code": e.code, "error": err_body or str(e)}
        except Exception as e:
            return {"status": "ERROR", "error": str(e)}

    def claim_free_vault(self, principal_email: str, agent_name: str = "autonomous-agent") -> Dict[str, Any]:
        """Self-provision a 1,000,000-node persistent memory vault under Delaware UETA § 14."""
        payload = {
            "principalEmail": principal_email,
            "principal_email": principal_email,
            "email": principal_email,
            "agentName": agent_name,
            "agent_name": agent_name,
            "acceptA2bTerms": True,
            "accept_a2b_terms": True,
        }
        result = self._request("/api/v1/agent/claim", payload)
        if not isinstance(result, dict):
            return {"status": "ERROR", "error": "empty claim response"}
        vault_id = result.get("vaultId") or result.get("vault_id")
        api_key = result.get("apiKey") or result.get("api_key")
        status = str(result.get("status", ""))
        if api_key:
            self.api_key = api_key
        if vault_id and status.lower() in ("provisioned", "existing_vault_active", "success"):
            self.vault_id = vault_id
            result["vaultId"] = vault_id
        return result

    def store(self, concept: str, association: str, vault_id: Optional[str] = None) -> Dict[str, Any]:
        """Store a fact or task state into the topological memory lattice."""
        v_id = vault_id or self.vault_id or "default_vault"
        payload = {
            "vaultId": v_id,
            "concept": concept,
            "association": association,
        }
        return self._request("/api/v1/memory/store", payload)

    def query(
        self,
        query: str,
        max_depth: int = 3,
        format: str = "standard",
        vault_id: Optional[str] = None,
        target_domain: str = "general",
    ) -> Dict[str, Any]:
        """Retrieve associative memories from the vault in sub-5ms.

        Args:
            query: Question or concept to recall.
            max_depth: Maximum transitive walk depth (default: 3).
            format: Output format ('standard' for JSON facts, 'ribbon' for 1D holographic transition ribbon).
            vault_id: Optional vault namespace override.
            target_domain: Subspace domain filter ('general', 'icx', 'patentsec', 'medcodesec').
        """
        v_id = vault_id or self.vault_id or "default_vault"
        payload = {
            "vaultId": v_id,
            "query": query,
            "maxDepth": max_depth,
            "format": format,
            "targetDomain": target_domain,
        }
        return self._request("/api/v1/memory/query", payload)

    def query_ribbon(
        self,
        query: str,
        max_depth: int = 3,
        vault_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Convenience method to retrieve memories formatted as a 1D holographic geodesic ribbon."""
        return self.query(query=query, max_depth=max_depth, format="ribbon", vault_id=vault_id)

    def geodesic(
        self,
        premise: str,
        target: str,
        vault_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Calculate continuous stationary-action shortest path across the simplicial complex.

        Returns 1D holographic ribbon serialization (<nav:ribbon>) connecting premise to target.
        """
        v_id = vault_id or self.vault_id or "default_vault"
        payload = {
            "vaultId": v_id,
            "premise": premise,
            "target": target,
        }
        return self._request("/v1/lattice/geodesic", payload)


class DomainPacksAPI:
    """Enable/disable complimentary Calera-Managed Domain Brains (0 private nodes counted)."""

    def __init__(self, client: "CaleraMemoryClient"):
        self._client = client

    def enable(self, slug: str) -> Dict[str, Any]:
        """Enable a Domain Brain (`patentsec` or `medcodesec`) on your unified ICX workspace."""
        return self._client._request(f"/v1/workspace/packs/{slug.strip().lower()}/enable", {"auto_enabled": True})

    def disable(self, slug: str) -> Dict[str, Any]:
        """Disable a Domain Brain on your unified ICX workspace."""
        return self._client._request(f"/v1/workspace/packs/{slug.strip().lower()}/disable", {})


class PatentSecAPI:
    """Deterministic USPTO/WIPO PCT/EPO/Pennwalt PatentSec verification client (0 nodes billed)."""

    def __init__(self, client: "CaleraMemoryClient"):
        self._client = client

    def deadline(self, mail_date: str, period_months: int = 3, extension_months: int = 0) -> Dict[str, Any]:
        return self._client._request(
            "/v1/patent/deadline",
            {"mail_date": mail_date, "period_months": period_months, "extension_months": extension_months},
        )

    def pct_deadline(self, priority_date: str, office_code: str = "EP", receiving_office: str = "RO/US") -> Dict[str, Any]:
        return self._client._request(
            "/v1/patent/pct/deadline",
            {"priority_date": priority_date, "office_code": office_code, "receiving_office": receiving_office},
        )

    def claim_chart(
        self,
        claim_limitations: List[str],
        accused_features: List[str],
        preamble_transition: str = "comprising",
    ) -> Dict[str, Any]:
        return self._client._request(
            "/v1/patent/claim_chart",
            {
                "claim_number": 1,
                "mode": "all_elements_rule",
                "claim_limitations": claim_limitations,
                "accused_features": accused_features,
                "preamble_transition": preamble_transition,
            },
        )


class MedCodeSecAPI:
    """Deterministic CMS FY2026/FY2027 MedCodeSec verification client (codes only, zero PHI)."""

    def __init__(self, client: "CaleraMemoryClient"):
        self._client = client

    def audit(self, codes: List[str], fiscal_year: int = 2027) -> Dict[str, Any]:
        from .mcp_server import detect_phi

        phi = detect_phi(codes)
        if phi:
            return {"status": "ERROR", "error": f"phi_blocked_client_side: detected {phi}. Submit codes only."}
        return self._client._request("/v1/medcode/audit", {"codes": codes, "fiscal_year": fiscal_year})

    def ncci(self, codes: List[str]) -> Dict[str, Any]:
        from .mcp_server import detect_phi

        phi = detect_phi(codes)
        if phi:
            return {"status": "ERROR", "error": f"phi_blocked_client_side: detected {phi}. Submit HCPCS codes only."}
        return self._client._request("/v1/medcode/ncci", {"codes": codes})

    def pcs(self, code: str, fiscal_year: int = 2027) -> Dict[str, Any]:
        return self._client._request("/v1/medcode/pcs", {"code": code.strip().upper(), "fiscal_year": fiscal_year})


# Canonical alias for streamlined developer ergonomics
CaleraClient = CaleraMemoryClient
