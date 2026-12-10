# Data engineering & data platforms

[Profile](../README.md) · [Software systems](software-engineering.md) · [Quantitative research](quantitative-research.md)

The central public evidence is **EbisRu**, where data construction is treated as an engineering system with explicit integrity, temporal meaning, partition identity and failure recovery.

## Review path

1. [Data engineering case study](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/data-engineering.md): ingestion, bounded processing, causal alignment, validation and atomic completion.
2. [Benchmark scope](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/benchmarks.md): verified archive recovery and a separately measured minute corpus.
3. [Architecture](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/architecture.md): features, future outcomes, inference and execution remain separate.
4. [Synthetic pipeline](https://github.com/abhichkrbrty/EbisRu/tree/main/demo): normalization, causal joins, partitioning and quality checks, with executable tests.
5. [Trading infrastructure](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/trading-infrastructure.md): provider contracts, state reconciliation and research-to-execution boundaries.

## What the evidence demonstrates

| Engineering concern | Evidence to inspect |
| --- | --- |
| Ingestion and historical backfill | Provider adapters, compressed archive recovery, persistent retrieval ledger |
| Integrity and reconciliation | Actual byte-count/SHA-256/gzip checks and per-session qualification |
| Bounded data processing | Serial session work and bounded batches rather than retaining the event corpus in RAM |
| Temporal semantics | Backward as-of alignment, freshness, strict-prior quotes, supported horizons and session calendars |
| Partitioned datasets | Columnar Parquet, session identity, staged writes and validated atomic completion |
| Restart safety | Interrupted work, valid-completion skip, changed-request rejection and corruption checks |
| Reproducibility | Frozen source identity, provenance, deterministic replay and future-suffix mutation checks |
| Broader stateful systems | [KalRu system design](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/system-design.md): PostgreSQL request/message state and Redis coordination |

The 464-million-event recovery and the 1.64-million-row minute corpus have different sources, resolutions and measurement scopes. See the benchmark page before using either number on a resume. Record counts are not independent modeling trials.

The verified EbisRu path is Python/Arrow/Parquet with bounded session processing. It is not presented as a Spark cluster, distributed compute benchmark, cloud warehouse, or deployed live streaming platform. SQL-backed application state is demonstrated separately through KalRu. Enterprise data-engineering experience is described at a high level without employer material.

## Supporting work

[Academic statistical processing](https://github.com/abhichkrbrty/SU_ResearchTask_USPresidentalElection2024) compares pure Python, pandas and Polars approaches; source datasets are not included and its original file-path assumptions limit turnkey reproduction. [Academic coursework](https://github.com/abhichkrbrty/IST-782---Applied-Data-Science-Portfolio) provides historical R/NLP/analytics context, with group attribution retained. Neither substitutes for flagship pipeline evidence.

## Resume use

**EbisRu — Financial Data Engineering & Research Infrastructure**

Built bounded historical data ingestion and conversion with integrity verification, causal alignment, partitioned columnar storage, deterministic replay and restart-safe completion. Link the data-engineering page and benchmark scope rather than a generic trading-project description.

Discussion topics: immutable completion identity; late/invalid observations; why newest-invalid data must not be replaced with stale state; recovery versus blind retry; partition authority; and the limits of one-machine resource measurements.
