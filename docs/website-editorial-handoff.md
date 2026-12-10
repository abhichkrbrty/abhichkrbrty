# Editorial handoff for the website workstream

[Profile narrative](../README.md) · [Data engineering](data-engineering.md) · [Software engineering](software-engineering.md) · [Quantitative research](quantitative-research.md)

This is a story and evidence brief for the separate website workstream, not a request to change its routes or deployments. The GitHub revision did not modify website repositories. Reuse the progression and facts below in a website-appropriate form rather than copying the documentation verbatim. Do not link unfinished routes from GitHub.

## The professional narrative

Abhi Chakraborty is an experienced hands-on engineer with more than a decade across software and engineering, current enterprise data-engineering work in insurance, and an MS in Applied Data Science from Syracuse University, completed in 2025. His work connects reliable data, persistent application state, computation, model evaluation, and usable interfaces.

The story is an expansion of an engineering practice, not three unrelated identities. Enterprise software and full-stack work lead naturally into data infrastructure; applied statistics and independent research add a rigorous way to evaluate intelligent systems. Lead with what he built and the decisions he owned. Avoid founder/CEO positioning and employer-specific details or metrics.

## EbisRu: the data had to be trustworthy first

**Problem:** price candles discard event order, quote changes, and decision conditions. High-resolution research needs a dependable historical record before a model result can mean much.

**Engineering:** frozen archive identities; actual byte/hash/gzip validation; bounded Python/Arrow/Parquet processing; explicit instrument/session partitions; separate features and future outcomes; completion journals and restart-safe acceptance. Explain one concrete edge case, such as an invalid newest quote remaining invalid instead of being replaced with stale valid state.

**Significance:** bounded memory makes large backfills manageable; completion semantics make interrupted work recoverable; provenance and temporal contracts make downstream conclusions auditable. These transfer to enterprise ingestion, reconciliation, historical backfills, and research platforms.

### Exact metric boundaries

| Population | Safe statement | Interpretation |
| --- | --- | --- |
| One archive recovery/conversion/validation run | 464,013,890 reported events; 108 payloads; 54 recovered sessions; six existing sessions reused | A 60-date detailed corpus, not 60 newly downloaded sessions |
| Same run | 11,641,136,204 compressed bytes; 157.6741169 minutes; observed peak process-tree RSS 871,366,656 bytes | Approximately 11.64 decimal GB, 158 minutes, and 0.871 decimal GB; observed sampling, serial work, not Spark or a distributed benchmark |
| Separate retained minute corpus | 1,643,940 observations; 4,230 instrument-session partitions; 2,115 dates | A separate metadata count; do not attach the recovery time or memory benchmark to it |

Use [the benchmark ledger](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/benchmarks.md) as the canonical numerical source. Do not merge the minute corpus with the recovery run or an earlier recent-minute snapshot.

## KalRu and Ruru: build the application around inference

**Problem:** an AI product needs identity, task execution, durable state, context, inference capacity, and a dependable response lifecycle. A model API alone supplies none of those application guarantees.

**Design:** product adapters and expert/skill composition organize generic execution; Ruru also has specialized product services. The Python/FastAPI runtime coordinates work. PostgreSQL owns durable requests, conversations, and structured context; Redis coordinates bounded work. Deterministic domain computation produces authoritative artifacts before language rendering. Inference providers and independently managed vLLM serving have their own boundary.

**Application:** Ruru demonstrates the complete path across a React/Next.js interface, trusted server-side identity, backend services, persistent conversation/context, generation, and delivery. Completion is persisted before a terminal success event. Semantic SSE is a response contract; do not promise token-by-token provider streaming or automatic event resume.

**Significance:** applications can reuse execution and state facilities while retaining product-specific behavior. The work demonstrates backend/full-stack architecture, API contracts, security boundaries, GPU service integration, and decisions about retries, authority, and failure. Historical qualification is not a statement of current public availability.

Canonical sources: [architecture](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/architecture.md), [Ruru case study](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/case-studies/ruru.md), [decisions](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/engineering-decisions.md), and [implementation status](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/implementation-status.md). These detailed documents were preserved.

## MemMapRu: continuity needs a lifecycle

Start with the distinction between a transcript, a candidate memory, active context, and model parameters. The original proposal explored local capture and user controls. Later committed browser-extension work implemented turn persistence, separate selection/context state, on-send context insertion, and browser-local extraction with fallback.

Connect this to the broader design concern in KalRu/Ruru: identity-scoped structured context with provenance, corrections, candidate authority, and bounded post-response learning. **Do not imply direct code migration or extension-to-runtime integration.** They are separate implementations. The extension has historical local development notes, not a current supported release/service qualification; some initial selection is automatic. Browser-local inference can still require downloads and supported hardware.

Use [the memory story](https://github.com/abhichkrbrty/Memmapru/blob/main/docs/memory-engineering.md) and [status ledger](https://github.com/abhichkrbrty/Memmapru/blob/main/docs/implementation-status.md). The original research archive remains historical.

## Quantitative research: increase the strength of the question

Present a progression: trustworthy observations → causal features → statistical references → temporal/recurrent models → interventions → execution-aware assessment. Explain why activity, latent state, uncertainty, direction, and executable opportunity are different objectives.

Trishul's sequence model uses a GRU state with multi-horizon distribution heads. Later native work separates recurrent encoding from an autoregressive path decoder. Early empirical/hybrid scenarios are a different family. A reset experiment can show memory use; a matched strong-control comparison asks whether that memory adds useful future information.

The substantive result is the research process and its discrimination between explanations. Nontrivial history/state representation was supported, while qualified directional alpha and economic advantage were not established. Some apparent gains weakened under stronger controls; some practical hypotheses were rejected and others remained inconclusive. Chronological later dates were partly historically exposed, and date dependence limits effective sample size. Eight additional capture dates are ready; their economic comparison is unscored and the related execution work paused.

Use [Trishul's case study](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/case-studies/trishul.md) for architecture and interventions. Explain calibration through coverage and interval width, not a claim that uncertainty predicts direction. Do not create a P&L story from descriptive state learning.

## Visual assets and recommendations

- [EbisRu recovery light](https://raw.githubusercontent.com/abhichkrbrty/EbisRu/main/assets/archive-recovery-light.svg) / [dark](https://raw.githubusercontent.com/abhichkrbrty/EbisRu/main/assets/archive-recovery-dark.svg): engineering measurements with a caption defining the run.
- [KalRu overview light](https://raw.githubusercontent.com/abhichkrbrty/Kala-Engine/main/assets/architecture/system-light.svg) / [dark](https://raw.githubusercontent.com/abhichkrbrty/Kala-Engine/main/assets/architecture/system-dark.svg): full application/runtime/inference overview; useful as a detailed preview with a simpler first-screen explanation.
- Mermaid sources embedded in the three specialization pages: causal feature/outcome separation, application request path, and research lifecycle. Additional model diagrams are in the Trishul case study; memory diagrams are in MemMapRu. Adapt these to the website's design system without adding unimplemented integration arrows.
- Use an experiment-design or qualitative findings visual for Trishul. No private market-derived score table, licensed chart, raw observation, or fitted parameter is cleared for reuse by this handoff. The public synthetic evaluator may illustrate general arithmetic only when labeled synthetic.
- Older KinetRu/MemMapRu ecosystem pictures are historical generic views; do not use them as current deployment diagrams. No new product screenshots were fabricated. Existing historical research charts require separate rights/provenance review before reuse.

## Writing and publication rules

Write in a professional first-person voice. Introduce each project through the problem, then explain one or two hard decisions, results, and significance. Define specialized terms before relying on them. Use diagrams to explain relationships, captions to define scope, and tables only for real comparisons. Consolidate limitations without burying them or interrupting every accomplishment.

Never copy private source, prompts, selection heuristics, domain rules, research parameters, market data, credentials, infrastructure endpoints, employer information, or business strategy. Public reference examples are independently written demonstrations, not production source. Do not claim current deployment, untouched out-of-sample qualification, profitable execution, or uniform application authorization without evidence.

The profile contact is [LinkedIn: abhi-chakraborty](https://www.linkedin.com/in/abhi-chakraborty/). An older public website source used a different, unhyphenated path; review that discrepancy in the website workstream rather than propagating it. No new website route was assumed complete by this GitHub revision.
