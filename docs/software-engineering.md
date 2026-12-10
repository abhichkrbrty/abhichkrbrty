# Software architecture & AI systems

**How should intelligent software divide expertise, memory, reasoning, and language?**

[Profile](../README.md) · [Quantitative research](quantitative-research.md) · [Data platforms](data-engineering.md)

The central software question in my independent work is how to compose intelligence. A language model can interpret and express information, but an application also has knowledge, specialized computation, retained context, execution policy, and a history of corrections. Giving those responsibilities separate owners makes them easier to improve and examine.

I developed **KalRu** around that architectural idea, **MemMapRu** around the continuity question, and **Ruru** as a domain-backed application that makes the composition tangible. **KinetRu** provides a complementary example of turning financial research into an interactive workspace.

<a id="continue-into-the-system"></a>
<a id="delivery-diagnosis-and-failure-behavior"></a>
<a id="engineering-questions-this-work-addresses"></a>
<a id="giving-state-a-durable-owner"></a>
<a id="implementation-and-publication-scope"></a>
<a id="keeping-computation-and-language-generation-separate"></a>
<a id="kinetru-the-application-side-of-integration"></a>
<a id="making-memory-explicit"></a>
<a id="operating-inference-as-its-own-concern"></a>
<a id="resume-use"></a>
<a id="review-path"></a>
<a id="separating-product-intent-from-reusable-execution"></a>
<a id="starting-with-an-application-request"></a>
<a id="supporting-application-work"></a>
<a id="what-these-decisions-enable"></a>

## KalRu's founding idea

The original architecture described a shared intelligence core for several products. Adapters would express product operations; experts would organize workflows; atomic skills would perform named work. Memory, knowledge, and learning would remain separate, while inference connected to replaceable models.

The ambition was reusable expertise. A better retrieval component, computation skill, or context policy could serve another product without moving that product's data into a common undifferentiated prompt. That is a design for reuse, not proof of autonomous intelligence compounding across applications.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="../assets/intelligence-composition-compact-dark.svg">
  <source media="(max-width: 640px)" srcset="../assets/intelligence-composition-compact-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../assets/intelligence-composition-dark.svg">
  <img alt="KalRu coordinates product intent, expert and skill execution, reasoning, knowledge, memory, learning and replaceable inference" src="../assets/intelligence-composition-light.svg">
</picture>

*Responsibilities are modular software boundaries. A component can be deterministic, model-backed, or a combination; the model does not own the whole architecture.*

## What each responsibility contributes

An **adapter** gives a product a narrow operation contract. An **expert** owns task composition. A **skill** provides a reusable computation or action. Their hierarchy separates the meaning of an application request from the implementation of its individual steps.

**Reasoning preparation** selects and assembles eligible context and policy metadata before inference. **Knowledge** supplies source records. **Memory** supplies scoped continuity. **Learning** records feedback or validates proposed state changes. These channels can evolve independently because a document, a remembered preference, and a correction are different kinds of information.

**Inference** supplies a model capability through a provider contract. **Workflows** coordinate execution; **evaluation** and execution traces expose what happened. The implementation includes these interfaces and mechanisms. A strategy label such as `verify` does not by itself create a verification algorithm, and generic learning events do not train model weights.

This is where architecture becomes useful rather than merely tidy. If a response is wrong, I can ask whether its source calculation, selected context, generation, or persistence was responsible. If a model changes, its transport and qualification can change without making it the owner of user memory or deterministic domain rules.

## Computation and language need different authority

Ruru integrates a private deterministic domain engine. Its calculations and encoded rules produce artifacts that can be identified and validated under the declared methodology. Language generation works from an eligible source package rather than supplying the underlying calculation.

The distinction does not certify that every domain claim is empirically true. It makes the system's reasoning inputs and authority inspectable. A fluent explanation cannot silently replace a missing source, broaden a bounded claim, or turn a generated inference into a user fact.

This arrangement is relevant to applications that combine specialist software with generative interaction: analytical assistants, scientific interfaces, enterprise workflows, and tools that explain the output of an existing computation engine.

## Ruru makes the architecture concrete

Ruru's original application idea joins specialized intelligence with personal continuity. A conversation can draw on prepared domain artifacts, the person's stated context, and completed interaction history while preserving their separate provenance.

The implementation extends from a React/Next.js interface through trusted application identity into the Python runtime, deterministic package integration, persistent context, inference, and response delivery. Personal Map records structured statements and corrections; a bounded learner proposes validated updates from completed user messages. The generated answer does not automatically become remembered truth.

A significant design lesson was that technical lineage alone is not a useful explanation. The private review history identified a need to expose the relationship among facts, derived evidence, rule application, and bounded claims—not merely list internal identifiers. The architecture separates those explanation responsibilities from language wording and from access to the complete private graph.

[The Ruru case study](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/case-studies/ruru.md) explains the idea, integration, implementation, and remaining qualification boundaries.

## MemMapRu and evolving context

MemMapRu's founding hypothesis was that memory should be observable and user-governed outside the model. Conversation history records what happened; selected context determines what is used now; structured memory retains information with scope and change semantics. Retrieval supplies a selection mechanism, while training changes parameters. These are related but different responsibilities.

The browser prototype implements capture, local state, selection, and context application. The later KalRu/Ruru implementation provides structured personal context and correction policies within an authenticated product. The core also has a MemMapRu adapter, but this does not establish extension-to-runtime integration.

Potential benefits—better continuity, trust, relevance, and correction quality—need outcome studies. The implemented separation makes those studies possible. [Memory research and comparative context](https://github.com/abhichkrbrty/Memmapru/blob/main/docs/research-context.md).

## Relation to established orchestration frameworks

LangChain, LangGraph, Semantic Kernel, AutoGen, and LlamaIndex already provide abstractions for models, tools, data, agents, or execution. Several support deterministic and model-driven computation together. KalRu's priority is its particular product/expert/skill hierarchy and the source/authority semantics developed in Ruru.

There is no controlled evidence that it is faster, cheaper, more accurate, or more reliable than those frameworks. A custom core offers semantic control and creates maintenance obligations. [The framework comparison](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/research-context.md) identifies the overlap, differences, and a useful future comparison method.

## Translating the architecture into operating software

The ideas required substantial implementation around them. Python/FastAPI exposes typed product operations. PostgreSQL owns durable conversations, requests, and context; Redis coordinates bounded work. The BFF resolves trusted identity. Provider-independent inference connects to separate vLLM serving. Semantic SSE carries the response lifecycle.

Those mechanisms support architectural properties. Durable request identity allows a completed retry to replay an answer. Stored context can survive a conversation window. Independent inference can change hardware/lifecycle without taking ownership of domain state. Completion is persisted before the client receives terminal success.

Ambiguous provider failure remains a real boundary: a database transaction cannot make a remote model call exactly once. Ordered skill workflows also have a narrower scope than a general durable graph executor. These tradeoffs are explained in the [engineering decisions](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/engineering-decisions.md), rather than hidden behind a generic architecture diagram.

## KinetRu and complete application ownership

KinetRu asks how a person can interrogate financial analysis. Its selected-session replay and analytical report views separate the unfolding event from a session-level assessment. Charts, selection state, loading, and backend data contracts have to agree for that experience to be useful.

The later Next.js/TypeScript implementation connects workspaces to an earlier research backend through server-side integration. It complements the current EbisRu program without establishing a direct current feed. [Application research case study](https://github.com/abhichkrbrty/Kinetru/blob/main/docs/full-stack-architecture.md).

## Professional relevance and technical continuation

This work combines system design, backend development, full-stack integration, AI composition, and technical decision-making. My professional software/solution-engineering background informs the architecture; independent projects let me own and test the entire path.

[KalRu intelligence architecture](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/intelligence-architecture.md) · [Detailed system architecture](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/architecture.md) · [Ruru](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/case-studies/ruru.md) · [Runnable public reference](https://github.com/abhichkrbrty/Kala-Engine/tree/main/examples/reference_runtime)

## Scope

The current evidence supports implemented components, selected historical qualification, and application integration at their recorded scopes. It does not establish a fully released current service, autonomous cross-product learning, general cognitive reasoning, or framework superiority. KinetRu retains route-policy/mock/testing gaps. The MemMapRu extension has historical local milestones rather than current release qualification. Private source, prompts, algorithms, personal data, and endpoints remain excluded; the public reference is independently written.
