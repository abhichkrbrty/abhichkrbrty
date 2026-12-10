# Abhi Chakraborty

**Software Engineering · Data Platforms · AI Systems · Quantitative Research**

I’ve spent more than a decade building and integrating software systems. Today I work in enterprise data engineering in insurance, and I completed my **MS in Applied Data Science at Syracuse University in 2025**. My independent work brings that software background together with data infrastructure, intelligent applications, and quantitative research.

I’m interested in the complete path from an incoming observation to something a person can use. That means understanding the data, designing the state and APIs around it, deciding where a model belongs, and handling the failures between those pieces. My projects let me follow that path across the application interface, backend, persistence, computation, and infrastructure.

**Explore by specialization:** [Data Engineering & Data Platforms](docs/data-engineering.md) · [Software Architecture & AI Systems](docs/software-engineering.md) · [Quantitative Research & Trading Engineering](docs/quantitative-research.md)

## What I build and research

A recurring question connects my work: **what has to be true before a system can make a useful decision?** In a data pipeline, that starts with knowing whether an observation is complete and available at the right time. In an AI application, it includes knowing who is asking, which context belongs to them, and whether the result was actually saved. In quantitative research, it means testing whether a model adds information beyond a simpler explanation.

I’ve built systems to investigate each part of that question. The projects below are different applications of the same approach: make the information flow explicit, preserve the state that matters, and test the boundaries where a plausible result can become an unreliable one.

<a id="selected-engineering-evidence"></a>

## Selected engineering projects

### EbisRu — building the data foundation for quantitative research

A price candle compresses a period of trading into a few numbers. It leaves out much of the sequence: which quote preceded a trade, how the spread changed, whether an observation was stale, and how much movement remained when a decision could have been made. I built **EbisRu**, a financial data and research system, to work with that richer history.

The modeling questions came with a substantial data-engineering problem. Historical archives had to be recovered, decoded, aligned, and turned into repeatable session datasets within a bounded memory budget. I separated retrieval integrity, event construction, causal features, future outcomes, and partition completion so that a failed stage could be investigated or resumed without treating partial work as finished.

One completed recovery processed **464,013,890 reported trade and quote records** from **108 compressed payloads across 54 recovered sessions** in approximately **158 minutes**, with **0.871 GB observed peak process-tree RSS**. The useful result was a research corpus with checked source identity, controlled resource use, and restart behavior I could inspect.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/abhichkrbrty/EbisRu/main/assets/archive-recovery-dark.svg">
  <img alt="EbisRu archive-recovery metrics: 108 payloads, 54 recovered sessions, approximately 158 minutes and 0.871 GB observed peak process-tree RSS" src="https://raw.githubusercontent.com/abhichkrbrty/EbisRu/main/assets/archive-recovery-light.svg">
</picture>

*The recovery worked session by session, validating completion before retiring staging data. The time and memory measurements belong to this run.*

These are the same concerns that make enterprise backfills difficult: source reconciliation, stable partition identity, bounded processing, and recovery after interruption. [Read the data-engineering story](docs/data-engineering.md) or inspect the [measurement details](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/benchmarks.md).

### KalRu and Ruru — engineering the application around the model

An intelligent application has to do useful work between model calls. It needs an authenticated application boundary, a way to route tasks, persistent conversations, relevant context, dependable execution, and a response contract the interface can recover from. I built **KalRu** as a modular Python/FastAPI runtime to manage those responsibilities together.

Product adapters translate application operations into expert workflows and smaller skills. Reasoning prepares the context for inference. PostgreSQL holds durable application state, Redis coordinates bounded work, and a separate inference layer connects to independently managed model serving. Deterministic domain computation produces inspectable source artifacts before a language model turns them into a response.

**Ruru** is the conversational reference application that brings this architecture together. Its React/Next.js interface calls a trusted server-side boundary, which resolves identity before invoking the backend. The backend manages profile readiness, canonical conversations, request identity, context, rendering, and persistence. A completed response is saved before the interface receives its terminal success event.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/abhichkrbrty/Kala-Engine/main/assets/architecture/system-dark.svg">
  <img alt="KalRu architecture separating application identity, generic and Ruru-specific execution, deterministic computation, persistent context, and independent inference" src="https://raw.githubusercontent.com/abhichkrbrty/Kala-Engine/main/assets/architecture/system-light.svg">
</picture>

*KalRu separates responsibilities inside a modular runtime and places GPU inference behind its own service boundary. Ruru uses specialized product services alongside the reusable platform facilities.*

Working across this stack made the tradeoffs concrete. A retry needs durable identity so it does not create another generation. A model provider needs independent capacity and failure policy. A generated answer needs a different authority from a deterministic fact. Those decisions are relevant to AI-native SaaS, enterprise assistants, backend platforms, and workflow automation. [Explore the software-engineering story](docs/software-engineering.md), the [Ruru case study](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/case-studies/ruru.md), or the [runnable public reference](https://github.com/abhichkrbrty/Kala-Engine/tree/main/examples/reference_runtime).

### MemMapRu — making continuity an application responsibility

The memory work began with a practical problem: a long conversation can contain useful preferences and corrections without making them easy to retain, inspect, or apply later. **MemMapRu** explored that problem through a browser-extension prototype with conversation capture, local storage, memory/context selection, and a visible context block in the next message. Later experiments added browser-local model extraction with a rule-based fallback.

The broader lesson was to give retained context its own lifecycle. In KalRu and Ruru, conversation history, structured personal context, inferred candidates, and deterministic sources occupy separate channels. They can be scoped, selected, corrected, and traced rather than quietly blended into a prompt. [Read the memory research and its connection to the runtime](https://github.com/abhichkrbrty/Memmapru).

### KinetRu — turning backend data into a usable workspace

**KinetRu** explores the application side of financial systems: chart workspaces, historical replay, day selection, report views, and server-side data integration. The later Next.js/TypeScript implementation uses same-origin API proxies, selected Clerk access checks, and HTTP polling for the live workspace. It made chart state, loading behavior, identity, and backend contracts part of one application problem. [Read the application case study](https://github.com/abhichkrbrty/Kinetru/blob/main/docs/full-stack-architecture.md).

## Engineering achievements in context

- **Archive recovery:** 108 payloads and 54 recovered sessions were checked using actual byte counts, SHA-256 digests, and full gzip reads. This established what the pipeline had received before research depended on it.
- **Bounded processing:** the 464-million-record run completed in approximately 158 minutes with 0.871 GB observed peak process-tree RSS. Serial session work and staging retirement kept resource use tied to the work in progress.
- **A separate minute corpus:** a metadata audit counted **1,643,940 observations in 4,230 instrument-session partitions across 2,115 dates**. This is a different dataset; it does not inherit the recovery run’s time or memory measurements.
- **Executable public contracts:** EbisRu’s synthetic pipeline/evaluator has 23 tests; KalRu’s reference runtime has 18. They exercise temporal support, isolation, replay, concurrency, and failure behavior without requiring private services or licensed data.

## Explore my work by specialization

<a id="choose-your-engineering-track"></a>

**[Data Engineering & Data Platforms](docs/data-engineering.md)** follows the construction of a trustworthy dataset: ingestion, archive recovery, integrity, temporal alignment, partitioned storage, and restart safety. It connects the EbisRu implementation to enterprise data-platform work.

**[Software Architecture & AI Systems](docs/software-engineering.md)** follows an application request across identity, orchestration, context, persistence, inference, and delivery. It explains the KalRu/Ruru design and supporting MemMapRu and KinetRu work.

**[Quantitative Research & Trading Engineering](docs/quantitative-research.md)** follows the research from causal observations and statistical controls to recurrent state, uncertainty, and execution-aware evaluation.

## Research and technical writing

With the data foundation in place, I investigated a harder question: what can a learned representation tell us that strong existing controls do not already explain? **Trishul**, a series of EbisRu market-state experiments, studies recurrent memory, latent trajectories, probabilistic forecasts, and alternative future paths.

The research separates learning market activity, retaining history, estimating uncertainty, predicting direction, and finding an executable opportunity. Some experiments showed meaningful state and history representation; the comparisons did not establish qualified directional alpha. The results are useful because they identify what was learned and which stronger claim the evidence could not support.

Start with [the quantitative research narrative](docs/quantitative-research.md) and [Trishul’s model and experiment story](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/case-studies/trishul.md). For software decisions, read [why KalRu separates computation, orchestration, state, and inference](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/engineering-decisions.md). Earlier academic and learning work remains available in the [complete project index](docs/project-index.md).

<a id="how-to-read-this-portfolio"></a>

## Professional background and contact

My background spans enterprise software development, solution engineering, full-stack applications, and current data-engineering work in insurance. Graduate study strengthened the statistical and modeling side of that work; my independent projects give me room to design and integrate the full system around it.

[Connect on LinkedIn](https://www.linkedin.com/in/abhi-chakraborty/) · [GitHub repositories](https://github.com/abhichkrbrty?tab=repositories)

The public repositories contain selected architecture, case studies, and independently written demonstrations. Larger implementations remain private. Detailed measurements and implementation status are retained in the project documents; employer information, restricted observations, private algorithms, and credentials are excluded. EbisRu is independent personal research. Historical qualification is distinguished from current deployment, and research results are distinguished from trading performance.
