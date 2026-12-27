"""Tokenizer registry and adapter tests (no optional deps required)."""

import pytest

from tokensentry.models import TokenCountKind
from tokensentry.tokenizers import CharacterEstimateTokenizer as PublicEstimate
from tokensentry.tokenizers.registry import (
    CharacterEstimateTokenizer,
    get_tokenizer,
    list_tokenizers,
    register_tokenizer,
)
from tokensentry.tokenizers.tiktoken_adapter import TiktokenTokenizer


def test_character_estimate_counts():
    tok = CharacterEstimateTokenizer()
    assert tok.count("") == 0
    assert tok.count("a") == 1
    assert tok.count("abcd") == 1
    assert tok.count("abcde") == 2


def test_character_estimate_is_never_exact():
    info = CharacterEstimateTokenizer().get_info()
    assert info.count_kind == TokenCountKind.ESTIMATE
    assert info.is_exact is False


def test_public_import_is_same_class():
    assert PublicEstimate is CharacterEstimateTokenizer


def test_registry_lookup_and_unknown():
    assert "character-estimate" in list_tokenizers()
    assert isinstance(get_tokenizer("character-estimate"), CharacterEstimateTokenizer)
    with pytest.raises(ValueError, match="Unknown tokenizer"):
        get_tokenizer("no-such-tokenizer")


def test_registry_rejects_duplicates():
    with pytest.raises(ValueError, match="already registered"):
        register_tokenizer("character-estimate", CharacterEstimateTokenizer)


def test_tiktoken_model_encoding_mapping():
    assert TiktokenTokenizer.get_model_encoding("gpt-4") == "cl100k_base"
    assert TiktokenTokenizer.get_model_encoding("gpt-3.5-turbo") == "cl100k_base"
    assert TiktokenTokenizer.get_model_encoding("gpt-4o") == "o200k_base"
    assert TiktokenTokenizer.get_model_encoding("gpt-4o-mini") == "o200k_base"
    assert TiktokenTokenizer.get_model_encoding("text-davinci-003") == "p50k_base"
    assert TiktokenTokenizer.get_model_encoding("gpt2") == "gpt2"


def test_tiktoken_registered_aliases_and_metadata():
    tok = get_tokenizer("tiktoken:gpt-4o")
    assert isinstance(tok, TiktokenTokenizer)
    info = tok.get_info()
    assert info.encoding == "o200k_base"
    assert info.count_kind == TokenCountKind.EXACT
    assert info.is_exact is True
    assert tok.count("") == 0  # empty text needs no encoder


def test_tiktoken_missing_dependency_message(monkeypatch):
    import builtins

    real_import = builtins.__import__

    def fake_import(name, *args, **kwargs):
        if name == "tiktoken":
            raise ImportError("no tiktoken")
        return real_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", fake_import)
    with pytest.raises(ImportError, match="openai-tokenizer"):
        TiktokenTokenizer().count("hello")
