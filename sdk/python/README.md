# Calera Agent Memory (`calera-agent-memory`)

> The plug-and-play **AI Memory Substrate** for Python agent swarms, LangChain, and CrewAI.  
> Eliminates LLM context rot with sub-5ms $O(1)$ topological associative memory.

---

## ⚡ Quickstart: 3 Lines of Code

```python
from calera_agent_memory import CaleraMemorySubstrate

# Auto-provisions a free 1,000,000-node persistent vault under Delaware UETA § 14
memory = CaleraMemorySubstrate(principal_email="developer@company.com")

# Drop directly into your agent or LLM chain
memory.save_context({"input": "Project Alpha deadline"}, {"output": "October 15, 2026"})
context = memory.load_memory_variables({"input": "When is the project due?"})
print(context["history"])
```

---

## Direct Client Usage

```python
from calera_agent_memory import CaleraMemoryClient

client = CaleraMemoryClient(api_key="your_optional_api_key")

# Claim free vault
vault_info = client.claim_free_vault("me@example.com", agent_name="my-researcher")

# Store fact into 4D topological lattice
client.store("NVDA_FY26_Rev", "Estimated at $168B based on datacenter expansion")

# Sub-5ms recall with zero token bloat (standard format)
results = client.query("NVDA revenue projection")
print(results)

# 1D Holographic Ribbon Mode (saves >40% prompt injection tokens)
ribbon = client.query_ribbon("NVDA revenue projection")
print(ribbon["ribbon"])
# Output:
# <nav:ribbon premise="NVDA_FY26_Rev" target="DATACENTER" steps=2 action=2.8400>
# NVDA_FY26_Rev -> DATACENTER_EXPANSION -> REVENUE_PROJECTION
# </nav:ribbon>

# Continuous Geodesic Navigation (stationary-action shortest path)
trajectory = client.geodesic(premise="NVDA_FY26_Rev", target="FREE_CASH_FLOW")
print(trajectory["pathway"])
print(trajectory["ribbon"])
```

---

## Built-In MCP Server (`calera-icx-mcp`)

Run the official PyPI ICX MCP server directly in Claude Desktop, Cursor, Antigravity, or VS Code — zero Node.js required:

```bash
pip install calera-agent-memory
calera-icx-mcp

# Or one-line via uvx (zero install)
uvx --from calera-agent-memory calera-icx-mcp
```

- **Zero-Key Mode:** Immediately exposes live deterministic PatentSec (USPTO/PCT/Pennwalt) & MedCodeSec (CMS FY2027 ICD-10/NCCI/PCS, codes only, zero PHI) tools plus `icx_claim_free_account`.
- **Unified ICX Mode (`ICX_API_KEY` set):** Connects to `https://icx.caleralabs.com/mcp` for `1,000,000` free private memory nodes + enabled Domain Brains (`0` nodes counted for official statutory/CMS datasets).

## Deterministic PatentSec & MedCodeSec Helpers

```python
from calera_agent_memory import CaleraMemoryClient

client = CaleraMemoryClient()
print(client.patentsec.deadline("2026-04-04", period_months=3))
print(client.medcodesec.audit(["I42.0", "J20.9", "J40", "Z99.FAKE", "99213"], fiscal_year=2027))
```

Pair with open-weight Calera Bedrock models on Hugging Face:
- [CaleraLabs/patentsec-12b-gguf](https://huggingface.co/CaleraLabs/patentsec-12b-gguf) (`icx.caleralabs.com/patentsec`)
- [CaleraLabs/medcodesec-12b-gguf](https://huggingface.co/CaleraLabs/medcodesec-12b-gguf) (`icx.caleralabs.com/medcodesec`)

## Key Advantages
- **Sub-5ms Recall:** $O(1)$ topological graph retrieval instead of slow vector database linear scans.
- **1D Holographic Ribbon:** Stationary-action shortest path serialization reduces prompt memory injection from 2,000+ tokens to an 80-token crystal chain.
- **Zero Hallucination Context:** Retains exact structured relationships without semantic degradation.
- **Free 1M Node Tier:** Agents can self-provision permanent memory vaults at runtime for $0.00.

