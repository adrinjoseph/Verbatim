# Verbatim

PDF question answering where every claim is backed by a verbatim quote checked against the source text. The system abstains when it cannot prove the answer.

## Status

**Plan only. Nothing is built, benchmarked, or deployed.** See `VERBATIM_SPEC.md` is not in repo; spec v1.0 dated 1 Dec 2026 is kept by the owner.

| Area | State |
|---|---|
| Repo skeleton, CI | in progress (Phase A) |
| Ingestion, retrieval, generation, agent loop | not started |
| UI, MCP server | not started |
| Azure deployment | not started |

## Planned design
- Hybrid retrieval: pgvector dense + `pg_search` BM25, fused with RRF
- Optional cross-encoder reranker (ONNX, CPU)
- Modes: `single_shot` and bounded `agentic`
- Quote verification and abstention on every answer
- Compared against dense-only, BM25-only, and a long-context baseline

## Quickstart
Not available yet.

## Configuration
See `.env.example`. Table added when config exists.

## Results

| Metric | Value |
|---|---|
| Recall@10 hybrid vs dense-only | not yet measured |
| Citation validity | not yet measured |
| Abstention precision / recall | not yet measured |
| p95 latency, cost per query | not yet measured |
| Cold start, peak RAM | not yet measured |

## Limitations
Text-based PDFs only in v1. Scanned PDFs rejected.

## Security
Planned: collection isolation enforced in SQL, three-stage guardrails, authorization never delegated to the LLM. Not yet implemented. See `SECURITY.md`.

## License
MIT. See `LICENSE`.
