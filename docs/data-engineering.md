# Data engineering & data platforms

[Profile](../README.md) · [Software systems](software-engineering.md) · [Quantitative research](quantitative-research.md)

My data-engineering work starts with a question that becomes more important as a system grows: can the next consumer tell what a dataset means, where it came from, and whether it is complete?

In enterprise insurance work, I approach data as part of an operating system of dependencies and consumers. My independent project, **EbisRu**, gave me a different environment in which to work through those same concerns. High-resolution financial research needed a reliable historical record before a model comparison could mean much. Building that record required ingestion, reconciliation, temporal reasoning, storage design, resource control, and recovery.

## Why I built the data foundation first

A candle records a period’s open, high, low, close, and activity. It compresses the sequence that produced them. Two periods can look similar at that resolution while having different quote changes, stale observations, spreads, and trade ordering. Those distinctions matter when the research question concerns a short decision horizon or the conditions under which a decision could have been executed.

EbisRu’s data foundation therefore works with both bar data and richer trade/quote records, retaining their different semantics. I wanted research inputs that could be reconstructed and checked independently of whichever model was fitted later. That led to explicit boundaries between source recovery, canonical observations, past-only features, and future outcomes.

## Recovering a corpus without making memory the unit of scale

The archive-recovery task involved 108 compressed payloads covering 54 additional trading sessions. Downloading the bytes was only the first stage. Each payload had to be decoded, interpreted under its provider’s record conventions, turned into usable observations, checked, and committed alongside six sessions already available locally.

I structured the heavy work around sessions and bounded batches. A stage could process part of the tape without retaining the complete corpus in memory. Once a session had a validated completion record, its temporary source staging could be retired. This made disk and memory requirements depend on the active work rather than the total historical population.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/abhichkrbrty/EbisRu/main/assets/archive-recovery-dark.svg">
  <img alt="Archive-recovery measurements: payload count, recovered sessions, elapsed time and observed process-tree memory" src="https://raw.githubusercontent.com/abhichkrbrty/EbisRu/main/assets/archive-recovery-light.svg">
</picture>

*The recovery pipeline used session-level completion as the point at which staging could be retired. Its resource measurements describe one completed run.*

Resource limits were acceptance criteria alongside correctness. Earlier milestones recorded a memory-budget breach, which remains part of the project history. The later recovery’s monitoring and bounded processing produced a useful, scoped result: hundreds of millions of reported records processed while the observed owned-process-tree RSS peak stayed below one gigabyte.

## Establishing what had actually arrived

Remote object metadata can help identify a source, but it cannot substitute for reading and checking the received payload. The recovery compared expected and received byte counts, computed actual SHA-256 digests, and performed full gzip decoding. A persistent retrieval ledger and frozen object identities made the accepted inputs traceable.

These checks solve different problems. A byte count can catch truncation; a digest can identify changed content; decompression can expose corruption; schema and record checks can find a payload that is intact but unsuitable for the intended dataset. Keeping them separate made a failure explainable instead of collapsing everything into “download succeeded.”

Provider adapters normalize historical responses behind a common contract. The source identity and adjustment limitations remain with the dataset, so a downstream model does not silently treat data from different acquisition paths as interchangeable. The [data-engineering implementation document](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/data-engineering.md) describes the checks in more detail.

## Constructing a timeline a model is allowed to see

For a feature at decision time, the important question is which information was available by that time. A later quote can be close in timestamp and still be unavailable to the earlier decision. EbisRu uses past-only alignment, including backward as-of joins and stricter prior-quote rules where trade classification requires them.

Validity and freshness belong in that timeline. If the newest eligible quote is invalid, searching backward for an older valid quote would make the current state look better than the observed record supports. The public synthetic pipeline includes this case: invalid current data stays invalid rather than being repaired with stale information.

Instrument and session identity are equally important. A temporal join must not cross instruments accidentally; a rolling calculation must not invent continuity across an overnight boundary. Exchange calendars and actual session closes govern the grids. Early-close sessions therefore contribute their real observation counts rather than a normal-day assumption.

```mermaid
flowchart TB
    A[Source records with identity and availability] --> B[Normalize order, validity and session boundaries]
    B --> C[Canonical observations]
    C --> D[Past-only features at the decision time]
    C --> E[Separately constructed future outcomes]
    D --> F[Inference / predictor input]
    D --> G[Matched research evaluation]
    E --> G
```

*Feature construction and outcome construction share a source but have different access rules. The predictor receives only the feature side.*

This separation made causality testable. A future-suffix mutation test changes later input and checks that earlier features remain unchanged. Independent reconstruction checks selected numerical fields and event windows. These tests ask whether the pipeline obeys its information contract, rather than only whether it produces plausible-looking values.

## Making a partition a dependable unit of work

I used compressed columnar storage for selective reading and batched processing. Partitioning by instrument and session gives the data a stable identity and gives recovery a manageable unit. Training sequences can be assembled from shared session data instead of duplicating a large tape for every experiment.

A file’s presence does not mean the partition is complete. The pipeline stages work, validates the outputs and dependencies, and records completion atomically. If execution stops before that point, the next attempt can distinguish incomplete work from a committed result.

The recovery record includes an actual interruption/restart, unchanged completion hashes on repetition, and a skip after staging retirement without redownloading or overwriting the accepted result. A changed request or a corrupt completion is rejected rather than silently accepted as a cache hit. This is the behavior I want from an enterprise backfill as well: repeatable work should be safe to resume, while different work should be identified as different.

## What the measurements mean

| Dataset / run | Result | Engineering significance |
| --- | --- | --- |
| Archive recovery | **464,013,890 reported events**, **108 payloads**, **54 recovered sessions** | A large event corpus was recovered through explicit integrity and qualification stages |
| Recovery resources | **157.674 minutes**, approximately **158 minutes**; **0.871 GB observed peak process-tree RSS** | Session-based, bounded work kept active resource use separate from total corpus size |
| Integrated detailed corpus | **60 sessions** after adding six reused sessions | Reuse had its own identity; existing sessions were not counted as new retrievals |
| Separate retained minute corpus | **1,643,940 observations**, **4,230 instrument-session partitions**, **2,115 dates** | A distinct columnar corpus was audited through its physical partition metadata |

The minute corpus is separate from the event-recovery experiment. Its row and partition counts do not carry the recovery run’s time or memory figures. The [benchmark document](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/benchmarks.md) retains exact units, receipt scope, and measurement limitations.

The result matters because it makes the research foundation inspectable. I can explain what arrived, which work completed, how much resource it used, and what happens when processing is repeated. Large counts alone would not answer those questions.

## Where the same design applies in enterprise systems

The financial domain supplied the data, but most of the difficult work was transferable. An enterprise historical backfill has similar needs: identify the source snapshot, reconcile what arrived, control memory, preserve temporal meaning, commit a complete unit, and recover without turning a retry into a duplicate or an overwrite.

The same approach is useful in ingestion platforms, reconciliation services, event-data processing, and research data platforms. It also improves collaboration: a modeler, analyst, or application engineer can consume a documented data contract instead of reverse-engineering the assumptions of an earlier script.

The EbisRu path uses Python, Arrow/Parquet, integrity checks, filesystem transactions, and bounded session processing. SQL-backed application state is another part of my work, demonstrated in [KalRu’s persistence and request design](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/system-design.md). My enterprise role is described here at a professional level; employer systems and business rules remain outside the public material.

## Supporting projects and executable examples

The [synthetic EbisRu pipeline](https://github.com/abhichkrbrty/EbisRu/tree/main/demo) is a small, network-free way to inspect normalization, quote support, temporal alignment, and session behavior. Its tests make the contracts concrete. The accompanying probabilistic evaluator demonstrates exact endpoint identity, missing-outcome handling, and date-weighted scoring on invented inputs.

Earlier [Python/pandas/Polars statistical processing](https://github.com/abhichkrbrty/SU_ResearchTask_USPresidentalElection2024) and [R-based academic analysis](https://github.com/abhichkrbrty/IST-782---Applied-Data-Science-Portfolio) show the analytical background behind this work. Their scale and reproducibility differ from the later infrastructure, and group work retains its attribution.

<a id="review-path"></a>
<a id="what-the-evidence-demonstrates"></a>
<a id="supporting-work"></a>
<a id="resume-use"></a>

## Continue into the implementation

[Ingestion and recovery](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/data-engineering.md) · [Architecture](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/architecture.md) · [Benchmarks](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/benchmarks.md) · [Research-to-execution boundaries](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/trading-infrastructure.md)

## Scope and remaining work

The resource figures describe one historical private recovery, with sampled owned-process-tree RSS and no complete portable hardware comparison. It was bounded serial processing, not a Spark or distributed-cluster benchmark. The minute audit counts physical partitions and rows; it does not establish independent statistical sample size or dataset completeness by itself.

The public examples are independently written demonstrations. Private research code, licensed observations, and employer material are excluded. Historical WebSocket/replay work is documented separately from activated streaming or a current production deployment. Detailed receipts and status remain in the [evidence map](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/evidence.md).
