# Abhi Chakraborty

**Independent systems builder & applied researcher**

I investigate how software can learn from an evolving environment, retain what matters, and turn computation into useful decisions. My work spans two connected questions: **can an artificial system develop an internal model of market behavior—and how should intelligent applications combine specialized knowledge, memory, reasoning, and language?**

I develop the ideas through complete systems: quantitative experiments with an execution boundary, reusable intelligence components, and applications through which people can inspect and use the results.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/research-ecosystem-compact-dark.svg">
  <source media="(max-width: 640px)" srcset="assets/research-ecosystem-compact-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/research-ecosystem-dark.svg">
  <img alt="Two research programs: EbisRu and Trishul study market behavior; KalRu, MemMapRu and Ruru investigate modular and persistent intelligence. KinetRu brings financial analysis into an interactive workspace." src="assets/research-ecosystem-light.svg">
</picture>

*The financial program investigates market behavior; the intelligent-application program investigates composition and continuity.*

<a id="choose-your-engineering-track"></a>
<a id="ebisru--building-the-data-foundation-for-quantitative-research"></a>
<a id="engineering-achievements-in-context"></a>
<a id="explore-my-work-by-specialization"></a>
<a id="how-to-read-this-portfolio"></a>
<a id="kalru-and-ruru--engineering-the-application-around-the-model"></a>
<a id="kinetru--turning-backend-data-into-a-usable-workspace"></a>
<a id="memmapru--making-continuity-an-application-responsibility"></a>
<a id="professional-background-and-contact"></a>
<a id="research-and-technical-writing"></a>
<a id="selected-engineering-evidence"></a>
<a id="selected-engineering-projects"></a>
<a id="what-i-build-and-research"></a>

## EbisRu — from market observations to systematic decisions

**Can predictive information be found, tested, and carried through to an executable decision?**

EbisRu is my quantitative research and systematic-trading environment. I began with established strategy controls and reproducible evaluation, then investigated recurring market states, conditional behavior, temporal patterns, order flow, neural forecasts, and the costs of acting on a prediction.

The work changed the questions I asked. Stable market regimes could be identified without producing an incremental trading advantage. Richer data could preserve information without making a predictor better. That progression led toward learned internal state and the Trishul research program, rather than an endless search for favorable backtests.

**Built:** an engine-independent path across market observations, causal representations, statistical and neural experiments, risk decisions, and PAPER execution contracts. The large historical-data system supports this research; its processing benchmarks live in the data case study.

[Research program](https://github.com/abhichkrbrty/EbisRu) · [Quantitative methodology](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/quantitative-research.md) · [Research-to-execution architecture](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/trading-infrastructure.md)

## Trishul — investigating artificial market understanding

**What would it mean for a system to perceive a developing market, remember its history, and imagine more than one possible future?**

Trishul is a distinct research program within EbisRu. It moves beyond choosing a fixed indicator set toward learning a persistent internal representation from chronological observations. I built statistical expectation models, recurrent observational learners, trajectory and scenario experiments, and interventions on perception, memory, and access to history.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/trishul-findings-compact-dark.svg">
  <source media="(max-width: 640px)" srcset="assets/trishul-findings-compact-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/trishul-findings-dark.svg">
  <img alt="Trishul findings distinguish represented market state, retained history, probabilistic futures, and the unresolved step to useful incremental prediction" src="assets/trishul-findings-light.svg">
</picture>

*The experiments exposed a gap between learning a state, retaining history, and adding predictive information.*

**Established:** nontrivial market-state/history representation and an experimentally observable distinction between retaining information and using it to predict. The work has not established qualified directional alpha. That finding narrows the research problem: which information, representation, and learning objective could add something beyond strong current-state controls?

[Trishul research identity](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/trishul.md) · [Models, experiments & findings](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/case-studies/trishul.md)

## KalRu — an architecture for composing intelligence

**How can an application combine expertise, computation, memory, and language without giving a single model responsibility for all of them?**

I designed KalRu around independently managed responsibilities. Product adapters express intent; experts compose atomic skills; reasoning prepares context and execution choices; knowledge, memory, and learning retain different kinds of information. Inference supplies replaceable model capabilities, while workflows and evaluation make the composition inspectable.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/intelligence-composition-compact-dark.svg">
  <source media="(max-width: 640px)" srcset="assets/intelligence-composition-compact-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/intelligence-composition-dark.svg">
  <img alt="KalRu coordinates product intent, expert and skill execution, knowledge, memory, learning, reasoning and replaceable inference; deterministic sources retain their own authority" src="assets/intelligence-composition-light.svg">
</picture>

*Specialized computation, retained context, and language can evolve through separate contracts.*

**Built:** reusable execution interfaces and a domain-backed application in which deterministic computation, persistent personal context, and generative language work together. Ruru translates that architecture into an end-to-end conversational product; its operational machinery supports the idea rather than defining it.

[KalRu architecture and vision](https://github.com/abhichkrbrty/Kala-Engine) · [Framework comparison](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/research-context.md) · [Ruru case study](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/case-studies/ruru.md)

## Continuity and interaction

**[MemMapRu](https://github.com/abhichkrbrty/Memmapru)** asks how meaningful memory can remain observable, selectable, and correctable outside a model. Its prototypes make that question tangible; the related KalRu/Ruru work develops structured context within an authenticated application.

**[Ruru](https://github.com/abhichkrbrty/Kala-Engine/blob/main/docs/case-studies/ruru.md)** investigates a specialized intelligence application: computed domain evidence and remembered personal context inform a conversation, with separate authority for each source.

**[KinetRu](https://github.com/abhichkrbrty/Kinetru)** brings financial research into an interactive environment for inspecting sessions, replaying developments, and examining analytical reports. It explores how a research result becomes something a person can investigate.

## Explore the work

[Quantitative Research & Trading Engineering](docs/quantitative-research.md) · [Software Architecture & AI Systems](docs/software-engineering.md) · [Data Engineering & Data Platforms](docs/data-engineering.md)

For comparative context, start with [the research and industry assessment](docs/research-context.md). The [complete project index](docs/project-index.md) retains supporting academic and historical work.

## Professional background

My independent work builds on 10+ years across software engineering, solution engineering, full-stack systems, and enterprise data engineering, including current work in insurance. I completed my **MS in Applied Data Science at Syracuse University in 2025**.

[LinkedIn](https://www.linkedin.com/in/abhi-chakraborty/) · [GitHub repositories](https://github.com/abhichkrbrty?tab=repositories)

These repositories present selected architecture, research findings, and independently written public demonstrations. Private implementations and restricted research remain excluded. Original project decisions are distinguished from scientific novelty, potential benefits from measured results, and research accomplishments from trading performance or current production availability.
