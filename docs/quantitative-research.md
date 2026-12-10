# Quantitative research & trading engineering

**From observing a market to testing whether a decision has value.**

[Profile](../README.md) · [Data platforms](data-engineering.md) · [Intelligent systems](software-engineering.md)

My quantitative research asks two connected questions. Does the market reveal information about its possible future development? If so, can that information support a decision after the conditions of execution are included?

I built **EbisRu** to investigate that complete problem rather than stop at a forecasting model. **Trishul** is the more ambitious representation-learning program within it: an investigation into whether a system can develop internal market state through observation and experience. **KinetRu** explores the human-facing side—how a researcher can inspect a session and understand an analytical output.

<a id="ask-several-different-questions-of-the-same-market"></a>
<a id="bring-the-forecast-back-to-a-decision"></a>
<a id="build-controls-before-assigning-value-to-complexity"></a>
<a id="chronology-is-necessary-but-the-research-history-matters-too"></a>
<a id="evaluate-a-distribution-as-a-distribution"></a>
<a id="first-establish-the-observation"></a>
<a id="from-temporal-networks-to-recurrent-market-state"></a>
<a id="limitations-and-public-scope"></a>
<a id="research-and-implementation-to-explore-next"></a>
<a id="result-boundary"></a>
<a id="resume-use"></a>
<a id="review-path"></a>
<a id="what-a-memory-experiment-can-establish"></a>
<a id="what-i-learned-from-the-results"></a>
<a id="what-to-assess"></a>

## Start with existing explanations

The initial EbisRu foundation reproduced conventional strategy controls and established one evaluation language for returns, costs, risk, and chronological research. The next experiments tested strategy families under periods, parameters, costs, delays, and perturbations. This supplied a reference for later complexity: a new representation should explain something the existing controls do not.

That priority belongs to a wider problem in quantitative finance. Repeatedly searching historical candidates can select accidental success; [research on backtest overfitting](https://carmamaths.org/resources/jon/backtest2.pdf) makes that danger explicit. My implementation uses frozen comparisons, walk-forward mechanisms, rejection records, and sensitivity checks. These are controls on the research process, not proof that all selection bias has been removed.

## From recurring states to useful information

The state-discovery work investigated whether a compact description of market conditions could be learned rather than assigned from a fixed vocabulary of regimes. Mixture and hidden Markov models found recurring structural state. Subsequent work asked whether stable transitions and state-conditioned behavior improved the outcomes that mattered.

The stronger usefulness claims did not survive the declared gates. That result was informative: descriptive regularity and exploitable conditional information are different objects. It prompted a move toward the temporal development inside a situation, rather than treating a stable cluster label as an intelligence system.

The historical morphology/pattern work similarly asked whether ordered behavior contained information beyond summary features and statistical controls. One attempted morphology run was quarantined after a protected-data access incident; it remains an implementation and process lesson, not qualified negative numerical evidence. Preserving that distinction prevents an invalid run from becoming a convenient scientific conclusion.

## Why richer observations became necessary

A candle preserves a summary, not the event sequence that produced it. Some questions require trade/quote timing, changing spread, quote age, displayed size, and flow. A retrospective price shape may be clear while the information needed to distinguish its continuation from a failed lookalike was unavailable at the decision point.

[Market-microstructure literature](https://arxiv.org/abs/1011.6402) provides context for investigating those observations. EbisRu uses the information its sources actually support, with explicit ordering, availability, and missingness. The broader archive and temporal data work enabled the experiments; it did not itself establish predictability. The [data-engineering portfolio](data-engineering.md) explains that foundation.

## Trishul: the internal-state hypothesis

The original Trishul question was whether an artificial observer could retain the market's developing context and use it to form expectations about several possible futures. A learned state might represent relationships that are awkward to enumerate as fixed indicators. It might also learn only the persistence, clock, and activity already visible to a strong reference.

I investigated that distinction through statistical expectation/residual models, recurrent multichannel forecasting, latent trajectories, conditional scenarios, native path prediction, and perception/history-access interventions.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="../assets/trishul-findings-compact-dark.svg">
  <source media="(max-width: 640px)" srcset="../assets/trishul-findings-compact-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../assets/trishul-findings-dark.svg">
  <img alt="Trishul experimental findings distinguish state, memory, future distributions, and incremental prediction" src="../assets/trishul-findings-light.svg">
</picture>

*The program measures separate capabilities. A positive result for one row is not evidence that the next row follows.*

A high-level recurrent model has state

$$
z_t=f_\theta(z_{t-1},x_t),
$$

where $x_t$ is the available observation. A forecasting interface estimates a future distribution from that state and the current context. The equation describes an established recurrent construction; the research concerns the information it preserves and the outcomes it improves.

### What the interventions revealed

A reset or snapshot experiment asks whether preceding history changes state-dependent behavior. A frozen probe asks which past or current properties can be recovered. A strong-control comparison asks a harder question: does the learned state add information beyond an adequate description of current conditions?

The experiments supported nontrivial state/history representation. In a later study, a retention-oriented objective improved historical reconstruction relative to the prediction-trained reference. The tested future-prediction combination did not advance. This is an important finding about the objectives: an encoder can become better at preserving the past without becoming better at identifying what matters next.

Other comparisons investigated observation density, access to longer history, numerical/visual/geometric perception, and matched contextual explanations. Some practical hypotheses were rejected; others remained inconclusive. The scientific result is a narrowing of explanations, not a universal rejection of machine learning in markets.

[Trishul's research identity](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/trishul.md) and [experiment case study](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/case-studies/trishul.md) give the model families and interventions their own space.

## Imagining futures is not the same as predicting direction

A system may model market activity, uncertainty, and typical trajectory shapes without identifying the sign of the next return. The early scenario references were empirical/hybrid constructions; later native models use a separate path decoder. These are different experimental families.

Forecast distributions need proper scores, coverage, width, support, and appropriate endpoints. The [proper-scoring literature](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf) supplies the statistical basis. Direction and economic utility still require their own assessments. A plausible path illustration is neither a calibration test nor evidence of a trading opportunity.

The [related-research assessment](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/research-context.md) compares the objectives with world models, latent dynamics, predictive representation learning, and recurrent forecasting. Trishul has not reproduced the action/reward/control results of those systems or competed on their benchmarks.

## Bring the research back to a decision

The value of a forecast depends on when it is available and what remains after acting. A delay consumes part of the original horizon. A midpoint move is not a fill. A favorable excursion selected after seeing the path is not a usable exit policy.

EbisRu's execution foundation makes those distinctions concrete through provider-independent contracts, risk/session checks, order identity, journals, reconciliation, and a PAPER-constrained adapter. A separate shadow runtime supports recorded replay. These are mechanisms for testing a decision under explicit constraints, not evidence that the research has reached profitable live operation.

KinetRu complements this with session inspection, replay, and reports from an earlier research-backend lineage. Its interface demonstrates the work of making an analytical result navigable; a direct current EbisRu integration remains unqualified. [Interactive research case study](https://github.com/abhichkrbrty/Kinetru).

## What the work contributes

The strongest accomplishment is a functioning environment in which an idea can be implemented, challenged, and connected to its operating assumptions. It supports financial data engineering, quantitative modeling, research tooling, and execution-aware software development as one engineering practice.

The research has distinguished recurring structure from conditional usefulness, retention from anticipation, uncertainty from direction, and faster recognition from executable value. Those distinctions determine what to build next. They also make the work relevant to quantitative development and applied research roles where rejecting an attractive but unsupported explanation is part of the job.

## Explore the technical record

[Research methodology](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/quantitative-research.md) · [Machine learning](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/machine-learning.md) · [Findings](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/research-findings.md) · [Execution architecture](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/trading-infrastructure.md) · [Synthetic evaluator](https://github.com/abhichkrbrty/EbisRu/tree/main/demo)

## Limits and remaining questions

No qualified prospective directional alpha, profitable live execution, or institutional-scale operation is established. Later-date studies were partly historically exposed; dependent date populations, source support, and execution assumptions constrain the conclusions. Some further fitting is source-permission gated. Latest targeted capture preparation is complete, but the economic comparison remains unscored and related execution work paused.

Public documentation reports architecture and qualitative scientific decisions. Private algorithms, fitted parameters, restricted observations, and numerical market-derived plots/tables remain outside the publication candidates. Full model reproduction requires private code and appropriate rights. The next meaningful step is a narrowly defined comparison on an appropriate confirming population, not a stronger adjective for the same result.
