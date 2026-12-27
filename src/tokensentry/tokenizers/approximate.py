"""Approximate tokenizer (character heuristic).

Single source of truth lives in registry.py; re-exported here so existing
imports keep working and both names are the same class.
"""

from tokensentry.tokenizers.registry import CharacterEstimateTokenizer

__all__ = ["CharacterEstimateTokenizer"]
