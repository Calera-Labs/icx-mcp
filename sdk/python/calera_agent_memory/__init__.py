"""Calera Agent Memory SDK — Plug-and-Play Epistemic Memory for AI Agents."""

from .client import CaleraMemoryClient, CaleraClient
from .langchain_memory import CaleraMemorySubstrate

__version__ = "0.4.1"
__all__ = ["CaleraMemoryClient", "CaleraClient", "CaleraMemorySubstrate"]
