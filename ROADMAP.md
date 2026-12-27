# Roadmap

Proposals, not release guarantees.

## v0.1.0 — Local foundation
- [x] Package and CLI scaffold
- [x] Basic statistics and repeated-line detection
- [x] Conservative whitespace optimizer
- [x] Baseline exact-line validator
- [x] Cross-platform CI (ubuntu/macos/windows) and JSON output

## v0.2.0 — Tokenizer support
- [x] tiktoken adapter (encodings + model aliases, exact counts)
- [x] Hugging Face tokenizer adapter
- [x] SentencePiece adapter
- [x] Explicit model/encoding metadata (TokenizerInfo) and tokenizer tests

## v0.3.0 — Prompt intelligence
- [ ] Section parser and source offsets
- [ ] Constraint/literal extraction
- [ ] Ambiguity and contradiction heuristics
- [ ] Conservative, balanced, aggressive profiles

## v0.4.0 — Skills and evaluation
- [ ] Agent Skills metadata validation
- [ ] Licensed benchmark corpus and harness
- [ ] Semantic preservation evaluation protocol
- [ ] Optional opt-in LLM adapter

## v1.0.0 — Stable toolkit
- [ ] Stable Python API and CLI compatibility policy
- [ ] Security review and cross-platform matrix
- [ ] Complete docs, migration policy, and release
