# Software architecture & AI systems

[Profile](../README.md) · [Data platforms](data-engineering.md) · [Quantitative research](quantitative-research.md)

**KalRu and Ruru** are the main evidence of backend architecture and end-to-end AI application integration. **Kinetru** is a supporting financial application case study. The public repositories distinguish independently written examples from private implementation.

## Review path

1. [KalRu architecture](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/architecture.md): applications, trusted BFF, API/auth, orchestration, experts, skills, reasoning, memory and inference.
2. [Ruru engineering case study](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/case-studies/ruru.md): practical UI/backend integration and application lifecycle.
3. [Engineering decisions](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/engineering-decisions.md): deterministic facts versus generated language, module/service boundaries, identity and recovery.
4. [System design](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/system-design.md) and [reliability](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/reliability.md): durable requests, conversations, source references and failure semantics.
5. [Runnable reference](https://github.com/abhichkrbrty/Kala-Engine/tree/main/examples/reference_runtime): scoped dispatch, provider substitution, SQLite replay, semantic SSE and failure tests.
6. [Implementation status](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/implementation-status.md): source revisions, inspected tests, historical qualification and remaining gates.

## Engineering questions this work addresses

| Question | Relevant evidence |
| --- | --- |
| How does a browser acquire trusted backend identity? | Auth.js BFF, server-side principal signing and scoped API contracts |
| How are behaviors composed? | Product adapters, expert workflows, atomic skills and separate side effects |
| What survives runtime replacement? | PostgreSQL repositories, canonical conversation ownership and durable request identity |
| What does a retry mean? | Payload fingerprints, replay, conflicts and explicit ambiguous-failure behavior |
| What may a model decide? | Deterministic source authority, rendering validation and bounded context |
| What does streaming completion guarantee? | Persistence before terminal semantic SSE completion; no implied token/resume contract |
| How does inference evolve independently? | Provider contracts, vLLM serving boundary, model/capacity policy |
| How is behavior inspected? | Workflow traces, execution envelopes, safe telemetry, health and evaluation contracts |

The web application extends established Next.js/Auth.js infrastructure and the Vercel AI Chatbot template. Product-specific integration is attributed separately from upstream framework/template foundations. The case study focuses on engineering, not the domain's commercial claims.

## Supporting application work

[Kinetru full-stack architecture](https://github.com/abhichkrbrty/Kinetru/blob/main/docs/full-stack-architecture.md) documents a source-audited Next.js/TypeScript application with charting, replay, API proxy routes and selected Clerk access checks. The current source also contains mock components, route-policy differences and no established current deployment qualification. It is supporting implementation evidence, not proof of a live trading service.

[EbisRu trading infrastructure](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/trading-infrastructure.md) adds Python provider ports, a PAPER-constrained adapter, risk interfaces, journals and a separate virtual shadow runtime.

## Resume use

**KalRu — Modular AI Orchestration & Application Runtime**

Architected modular Python/FastAPI execution and integrated an authenticated React/Next.js application with durable state, structured context, semantic SSE and independently managed inference. Link architecture, the Ruru case study, decisions and the runnable reference.

Interview topics: modular runtime versus network services; durable idempotency versus exactly-once provider execution; context authority; BFF trust; side-effect failure; observability without sensitive payloads; and engineering qualification versus release readiness.
