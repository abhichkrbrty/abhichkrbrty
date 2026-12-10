# Data engineering & data platforms

**Build a dataset whose meaning survives the journey from observation to decision.**

[Profile](../README.md) · [Quantitative research](quantitative-research.md) · [Software architecture](software-engineering.md)

A research result depends on what the data meant at the time of the decision. My data-engineering work makes that dependency explicit: which observation was available, how it was interpreted, what remained unknown, and whether a later consumer can reconstruct the same input.

In EbisRu, the purpose is quantitative research and systematic decisions. In my enterprise insurance work, the consumers and domain differ, while ownership, temporal meaning, quality, reconciliation, and reliable delivery remain central concerns. Employer systems and business rules stay outside this public portfolio.

<a id="constructing-a-timeline-a-model-is-allowed-to-see"></a>
<a id="continue-into-the-implementation"></a>
<a id="establishing-what-had-actually-arrived"></a>
<a id="making-a-partition-a-dependable-unit-of-work"></a>
<a id="recovering-a-corpus-without-making-memory-the-unit-of-scale"></a>
<a id="resume-use"></a>
<a id="review-path"></a>
<a id="scope-and-remaining-work"></a>
<a id="supporting-projects-and-executable-examples"></a>
<a id="supporting-work"></a>
<a id="what-the-evidence-demonstrates"></a>
<a id="what-the-measurements-mean"></a>
<a id="where-the-same-design-applies-in-enterprise-systems"></a>
<a id="why-i-built-the-data-foundation-first"></a>

## The research problem that demanded a data platform

The EbisRu program investigates market behavior, predictive information, and execution. Some questions can use bars; others require the sequence of trades and quotes. A completed candle cannot recover within-period order, quote age, or changing decision conditions.

I therefore built the data layer around multiple representations with explicit semantics, rather than treating finer resolution as a universally better dataset. A one-second midpoint observation, a trade record, and a minute bar answer different questions. Increasing their volume cannot repair missing information or make a causal research design automatic.

[The EbisRu research story](https://github.com/abhichkrbrty/EbisRu) explains why those distinctions led from conventional controls toward microstructure and learned market state.

## A data contract for information availability

The key architectural choice was to separate observations, past-only features, and future assessment data. A model should receive the information available at the decision; the evaluator can later open the corresponding outcome through a different interface.

```mermaid
flowchart TB
    S[Source observations and provenance] --> C[Canonical instrument and session timeline]
    C --> X[Available information at the decision]
    C --> Y[Separate supported future outcomes]
    X --> P[Feature-only prediction]
    X --> E[Matched research evaluation]
    Y --> E
    P --> E
```

*One historical source, different access contracts. The evaluator's future information never becomes a repair mechanism for earlier features.*

Backward temporal alignment makes this concrete. A later quote cannot improve the state seen by an earlier decision. An invalid latest quote must remain invalid rather than be replaced with an older valid quote and called current. Instrument identity prevents cross-symbol joins; session boundaries prevent fictitious overnight continuity.

These decisions matter outside finance. Enterprise systems also need to distinguish effective time, availability, corrections, and the state a consumer actually saw. A table can be internally consistent yet answer the wrong historical question.

## Reconciliation before interpretation

Provider adapters normalize retrieval into canonical records while retaining provenance and source limitations. Validation examines timestamp ordering, identities, duplicates/conflicts, schema, expected populations, calendar boundaries, and target-specific missingness.

Physical integrity is a separate layer: actual bytes, content digests, and complete decompression checks establish what arrived. They do not certify that the provider semantics match the intended question. Likewise, matching row counts alone does not establish a complete research population.

An independent reconstruction of selected fields and event windows tests meaning more directly. Future-suffix mutation asks whether changing later input leaves earlier features unchanged. Replay/incremental comparisons ask whether different execution paths implement the same contract.

## Partitioning work without changing the experiment

I used instrument/session partitions and compressed columnar storage for selective reading and bounded batches. Shared session data can support different experiments without duplicating a full tape into every training sequence.

Staging, validation, and accepted completion have separate states. Interrupted work remains distinguishable from a committed partition, and a changed request cannot silently reuse a completion for different work. This makes repeated construction and restart behavior part of the dataset's identity.

The archive-recovery implementation processed sessions serially and retired staging after accepted completion. Its usefulness is a bounded and explainable backfill—not a claim that the project ran a distributed Spark benchmark.

## Scale as supporting evidence

One completed private recovery/conversion/validation run processed **464,013,890 reported market events**, recovering **108 payloads across 54 sessions**. It completed in approximately **158 minutes** with **0.871 decimal GB observed peak process-tree RSS**; six existing sessions were reused to form a 60-date detailed corpus.

A separate retained minute corpus contains **1,643,940 observations**, **4,230 instrument-session partitions**, and **2,115 dates**. That dataset does not inherit the recovery run's time or memory measurements.

The significance is the combination of bounded work, source reconciliation, and repeatable acceptance. The research needed substantial data history, but processing volume was a means to the scientific question. Exact units, receipts, prior failures, and limits remain in the [benchmark ledger](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/benchmarks.md) and [detailed data case study](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/data-engineering.md).

## What the design establishes—and what remains unmeasured

The implementation establishes causal boundaries, explicit support, traceable source identity, accepted partitions, and restart-safe behavior under the recorded checks. Those are transferable properties for historical backfills, event pipelines, reconciliation, and research data platforms.

It does not establish faster throughput than a distributed engine, lower cost than another platform, or universal source correctness. No controlled competitor benchmark was run. The appropriate future comparison would use the same inputs and acceptance criteria, including temporal correctness and failure recovery rather than only rows per second.

## Supporting engineering and analytical work

KalRu supplies another data-system setting: durable application state and structured persistent context that evolve under ownership and correction rules. [Memory and context](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/memory-and-context.md) connects that work to intelligent applications.

Earlier [Python/pandas/Polars analysis](https://github.com/abhichkrbrty/SU_ResearchTask_USPresidentalElection2024) and [graduate R/statistical work](https://github.com/abhichkrbrty/IST-782---Applied-Data-Science-Portfolio) provide analytical background with their original scope and group attribution. They are supporting work, not distributed-platform scale claims.

## Inspect a small executable contract

The [public synthetic pipeline and evaluator](https://github.com/abhichkrbrty/EbisRu/tree/main/demo) illustrate temporal alignment, invalid current state, session support, and outcome scoring on invented inputs. They are independently written demonstrations; full private research is not publicly reproduced.

[Data architecture](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/architecture.md) · [Detailed implementation](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/data-engineering.md) · [Benchmarks](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/benchmarks.md) · [Quantitative context](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/research-context.md)

## Scope and next questions

The recovery measurements belong to one serial historical run with sampled process-tree memory. Dataset counts are not independent statistical sample sizes. Provider conditions/corrections, incomplete paths, support selection, and research exposure remain constraints. Private code, licensed observations, employer information, and infrastructure details are excluded.

Further work would test broader source coverage and the next declared research population while preserving these contracts. More data is useful only when it resolves an actual limitation of the downstream question.
