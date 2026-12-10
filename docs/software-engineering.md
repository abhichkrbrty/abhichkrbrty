# Software architecture & AI systems

[Profile](../README.md) · [Data platforms](data-engineering.md) · [Quantitative research](quantitative-research.md)

My software-engineering background spans enterprise applications, backend integration, solution engineering, and full-stack development. In my independent work, I’ve taken responsibility for the complete application path: the interface a person interacts with, the API behind it, the state it owns, the computation it invokes, and the failures it needs to survive.

**KalRu** grew out of that kind of integration problem. An AI-native application needs a model, but it also needs a dependable way to decide what work to perform, which context to use, who owns the result, and what the client should see if a dependency fails. I separated those concerns into a modular Python/FastAPI runtime and used **Ruru**, a conversational application, to bring them together end to end.

## Starting with an application request

The most useful way to understand the architecture is to follow a request. A person submits text through Ruru’s React/Next.js interface. A server-side application boundary resolves their session and access policy, then calls the backend with a server-authenticated principal. The browser supplies the interaction; it does not choose the backend identity or receive the model-serving credentials.

That boundary is often called a backend for frontend, or BFF. It keeps application authentication and upstream integration in one trusted server layer. The Python product service can then reason about an owned request rather than accepting an arbitrary user or conversation identifier from the browser.

The backend resolves a canonical conversation, checks readiness, reserves the logical send, prepares its context, and invokes rendering. The client receives semantic events for progress, text, completion, or failure. A terminal completion follows the durable assistant-message write, giving the interface a meaningful success signal.

```mermaid
flowchart TB
    A[Application interaction] --> B[Trusted BFF and identity]
    B --> C[Owned request and conversation]
    C --> D[Context and deterministic preparation]
    D --> E[Rendering / inference]
    E --> F[Persist completed response]
    F --> G[Terminal response to the client]
```

*This is the Ruru product path at a high level. The detailed sequence includes readiness checks, replay, admission, failure, and learner behavior.*

## Separating product intent from reusable execution

In the generic platform path, a product adapter translates an application operation into an expert task. An expert composes a workflow from atomic skills: small named units such as retrieval, calculation, or inference preparation. The workflow runner passes request/context/prior-step values into those units and records their status and duration.

This gives a product a place to express its behavior without embedding every concern in one request handler. It also makes a failure easier to locate: a failed computation, a missing skill, and a failed side effect can have separate traces. The current runner executes ordered steps; the design does not depend on turning every module into a network service.

Ruru also has specialized product services for profile readiness, conversation ownership, idempotency, context selection, rendering, and message lifecycle. They reuse platform facilities without being forced through an artificial generic adapter hop. That was an important architectural choice: reusable infrastructure should support a product’s invariants rather than flatten them into a single universal call graph.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/abhichkrbrty/Kala-Engine/main/assets/architecture/system-dark.svg">
  <img alt="KalRu architecture with separate generic orchestration and Ruru product paths, shared persistence/context facilities, and independently hosted inference" src="https://raw.githubusercontent.com/abhichkrbrty/Kala-Engine/main/assets/architecture/system-light.svg">
</picture>

*Adapters, experts, skills, and product services are modular application code. Deterministic domain logic is a package integration; GPU model serving is an independent HTTP boundary.*

## Giving state a durable owner

Network retries made request identity a first-class concern. A client can lose a connection after work has begun, or two workers can encounter the same logical send. Ruru binds an opaque send key to an owned conversation and a payload fingerprint. A matching completed retry replays the stored answer; a changed payload conflicts; active execution is reported as in progress.

PostgreSQL supplies the durable request and message records. Redis supplies rate limits and coordination for bounded work. Those are different jobs: an ephemeral counter cannot be the authority for what a user already submitted or what answer was completed.

The database cannot make a remote inference call part of one atomic transaction. An ambiguous interruption can therefore require an explicit new send rather than an automatic provider retry. I treated that boundary as a design constraint and tested the public reference around concurrency, persistence failure, disconnection, and restart replay.

Conversation identity and profile revision are also separate. Updating the profile changes future context without rewriting earlier messages or silently creating a new canonical conversation. These are application consistency decisions, not model-prompt behavior.

## Making memory explicit

The earlier **MemMapRu** browser prototype explored what it takes to retain and apply useful information from a conversation. It separated captured turns, memory selection, suggested/active context, local persistence, and visible context applied to a later message. The [memory research story](https://github.com/abhichkrbrty/Memmapru) explains the original experiment and its limitations.

The same question appears at the server boundary in KalRu and Ruru. A conversation window provides recent interaction. Structured personal context has source, ownership, status, and correction semantics. A candidate inference has a different authority from a user statement. A deterministic source artifact has a different authority again.

Ruru’s context assembly selects eligible retained items and keeps internal references for provenance. The conversational learner proposes bounded updates from completed owned user messages. Failed learning does not invalidate a response that has already completed. This lets continuity become an inspectable application capability rather than an unbounded accumulation of generated text.

Persistent context is distinct from training model weights. It is also distinct from the recurrent latent state used in my market-model research. Both involve history, but they have different storage, ownership, and evaluation contracts.

## Keeping computation and language generation separate

Ruru integrates a deterministic domain package that prepares validated artifacts. Rendering consumes those sources along with bounded conversation context. This makes the source computation testable and reusable while allowing language generation to change independently.

The model’s job is to produce a response under that contract. It does not become the authority for a calculation merely because it can explain one fluently. Lineage, preparation, and validation add work, but they give me a way to investigate whether an error arose in source construction, context selection, generation, or persistence.

The reasoning layer prepares context and strategy metadata before delegating to inference. It is an application preparation layer, with explicit retrieval and provider selection, rather than an assumption that a strategy name guarantees an answer’s correctness.

## Operating inference as its own concern

Model serving has different hardware and lifecycle needs from an API process. I kept provider transport and model/capacity policy behind an inference interface, and the vLLM serving image separate from business logic and the application database.

This made it possible to use local substitutes in tests and an OpenAI-compatible HTTP contract for self-hosted serving. Model choice still requires qualification: structured output, timeouts, context support, and resource behavior vary. Capacity leases, backend health, bounded admission, and circuit state give the runtime a way to respond to overload or interruption.

Historical records describe Qwen/vLLM qualification on RunPod and backend deployment work. The implementation documents distinguish those records from a claim that the later complete application is currently online. The service boundary itself is useful beyond this product: an application can evolve without owning GPU startup inside every workflow.

## Delivery, diagnosis, and failure behavior

Ruru uses semantic server-sent events for progress and response lifecycle. Its strict renderer can return one validated text delta after generation. The important contract is that the client can distinguish provisional text from a response whose durable completion is confirmed.

Operational traces and events preserve request correlation, workflow outcomes, durations, and safe failure categories. They give an operator a path through the execution without requiring normal logs to contain a user’s private context or raw provider payload. The [reliability document](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/reliability.md) explains the behavior around dependency failure and partial work.

The public KalRu reference is intentionally small enough to run without private packages or credentials. Its 18 tests cover scoped dispatch, duplicate requests, replay, bounded safe retry, validation, and failure after a text delta. It makes selected architectural contracts executable; the larger application has its own private source and test record.

## KinetRu: the application side of integration

**KinetRu** tackles another part of the stack: turning structured financial data into a workspace a person can navigate. The later Next.js/TypeScript source includes charting, available-day discovery, replay controls, report fetching, same-origin proxy handlers, and selected Clerk session/access guards.

Its live workspace polls HTTP endpoints for status, signals, and bars. The interface has to maintain chart and selection state while requests load or fail. Replay and report views make the upstream contract a product-interaction problem, not simply a data fetch. Some components remain mock/demo surfaces, which the [application case study](https://github.com/abhichkrbrty/Kinetru/blob/main/docs/full-stack-architecture.md) separates from integrated paths.

## What these decisions enable

The reusable pieces address common needs in AI-native SaaS, enterprise assistants, workflow automation, and backend platforms. A new product can have its own operation contract and context policy while reusing execution, inference, and persistence interfaces. The implemented registries and multiple adapters establish that extension structure; Ruru supplies the clearest end-to-end application example.

For senior engineering and architecture work, the value lies in connecting the decisions across layers: identity affects data ownership; data ownership affects context; context affects inference; inference failure affects the message lifecycle; and that lifecycle determines what the interface can safely tell a user. These are the tradeoffs I want to make visible in a technical review.

<a id="review-path"></a>
<a id="engineering-questions-this-work-addresses"></a>
<a id="supporting-application-work"></a>
<a id="resume-use"></a>

## Continue into the system

[KalRu architecture](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/architecture.md) · [Ruru end-to-end case study](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/case-studies/ruru.md) · [Engineering decisions](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/engineering-decisions.md) · [Runnable reference](https://github.com/abhichkrbrty/Kala-Engine/tree/main/examples/reference_runtime) · [MemMapRu](https://github.com/abhichkrbrty/Memmapru)

## Implementation and publication scope

KalRu/Ruru’s source, test definitions, deployment records, and current local work have different evidence scopes, retained in the [implementation-status document](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/implementation-status.md). The later complete release remains gated; current production availability is not established here. The public example is independently written, and private source, prompts, domain rules, user data, and endpoints remain excluded.

The web application extends the Vercel AI Chatbot template and established Next.js/Auth.js infrastructure; product-specific integration is distinguished from those foundations. KinetRu’s route policies and mock surfaces differ across paths, and its current full application/deployment qualification is not established. Stream resumption, universal token-level streaming, distributed DAG execution, online model-weight training, and production Qdrant rollout are not implied by this narrative.
