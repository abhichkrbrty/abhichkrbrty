# Quantitative research & trading engineering

[Profile](../README.md) · [Data platforms](data-engineering.md) · [Software systems](software-engineering.md)

My quantitative work asks how much can be learned about a market from the observations available at a decision, and how to tell whether that learning is useful. **EbisRu** is the data, modeling, and execution foundation for that work. **Trishul** is a series of observational-model experiments within it, exploring recurrent history, latent market state, and probabilistic futures.

The work combines software and statistics. A model comparison depends on the timeline that produced its inputs, the population on which it was fitted, the reference it is compared with, and the assumptions used to turn a forecast into a decision. I built infrastructure to make those dependencies explicit, then used it to investigate a sequence of increasingly demanding questions.

## First, establish the observation

The data problem came before the model problem. Price bars are useful summaries, but high-resolution questions also need trade/quote ordering, freshness, displayed spread, and observation support. An apparent signal can be created by joining a trade to a quote from the future or by carrying stale state across a gap.

EbisRu’s historical work separates normalized observations, past-only features, and supported future outcomes. Exchange-session boundaries and early closes are explicit. A missing path stays unsupported rather than becoming a zero-return example. The archive recovery and separate minute corpus described in the [data-engineering story](data-engineering.md) supplied this foundation.

This is market microstructure at the level the retained source can support: best quotes, trades, displayed touch state, activity, and qualified pressure proxies. The distinction between an observed quote and an executable order book remains important throughout the research.

## Ask several different questions of the same market

A model may learn that a period is active, volatile, or persistent. That can improve its forecast of the size or distribution of future movement. It does not necessarily tell the model which direction price will move.

A useful market-state representation is another objective. It may retain history or organize recurring behavior into a compact state. That representation becomes interesting for prediction only if a matched assessment shows information beyond the current observations and a strong reference.

Uncertainty estimation asks whether the forecast distribution describes the range of possible outcomes. Directional prediction asks which side is more likely. Execution asks whether enough favorable movement remains after the decision can be acted on, with spreads, delay, and liquidity constraints. I evaluate these questions separately so that success on one does not silently become a claim about another.

## Build controls before assigning value to complexity

The statistical work includes constants, persistence and momentum controls, regularized regression/logistic models, and clustering, mixture, and hidden Markov state models. A recurring state or a stable transition pattern is a descriptive result. The next question is whether it adds future-outcome information beyond simple causal inputs.

Strong dynamic-state and clock controls became particularly important. Slowly changing or overlapping market summaries can be forecast surprisingly well by persistence. A recurrent model can also encode activity, volatility, or time of day. Without a reference that already sees those explanations, a score gain can overstate what the learned representation contributes.

I therefore compare methods on matched supported keys and preserve the target-specific population. A method does not get a favorable comparison by silently dropping difficult rows or by being scored on different outcomes. Common readout classes and explicit capacity controls help separate a representation’s information from a more powerful evaluator.

```mermaid
flowchart TB
    A[Trustworthy sources and causal observations] --> B[Freeze populations, targets and exposure]
    B --> C[Earlier fits and calibration]
    C --> D[Statistical controls and learned models]
    D --> E[Matched later-date assessment]
    E --> F[Uncertainty, dependence and practical effect]
    F --> G[Delay, remaining movement and execution constraints]
    G --> H[Retain, reject or leave inconclusive]
```

*The research advances through separate questions. A completed fit, a better statistical score, and an economically useful decision are different milestones.*

## Chronology is necessary, but the research history matters too

Training-only transformations and earlier fitting/calibration keep later information out of model preparation. Session boundaries prevent fictitious overnight sequences. Purging and horizon-support rules address overlapping feature and outcome windows. Future-suffix mutation and independent inference readers test whether the implementation respects the information boundary.

A chronological label alone cannot restore an untouched test set. Several retained dates had already been examined during development, so their later-date results remain exposed development evidence. That history affects how strongly I can interpret a result, even if the code’s train/evaluation split is chronologically correct.

The unit of uncertainty matters as well. Dense nearby observations and correlated instruments share information. Paired date/session comparisons and cluster-level resampling preserve more of that dependence than treating every row as an independent trial. Multiplicity and practical-effect criteria keep an exploratory family from being summarized by its most favorable member.

## From temporal networks to recurrent market state

Earlier completed neural work used a causal temporal convolutional encoder with multiple forecast heads. Train-only transforms, masks for unsupported targets, and independent feature-only inference made training and serving separate engineering concerns. The experiment produced some distributional improvements, with weak direction and inconsistent benefit from richer inputs.

Trishul extended the question to a recurrent state. In a recurrent model, the new observation updates a compact learned summary of the preceding sequence. At a high level, that is

$$
z_t = f_	heta(z_{t-1}, x_t),
$$

where $x_t$ is the observation available at time $t$ and $z_t$ is the retained state. The research asks what this state preserves, which future quantities can be estimated from it, and how much it adds beyond a strong causal control.

The implemented sequence model uses a gated recurrent encoder and probabilistic heads. Later native models add their own path decoder and sampling interface. Frozen probes, current-state comparisons, reset/snapshot tests, and direct-history/retention interventions examine the representation from different angles. The [Trishul case study](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/case-studies/trishul.md) explains these experiments and the differences among the model families.

## What a memory experiment can establish

A reset intervention replaces the accumulated recurrent state and asks how subsequent assessments change under the declared procedure. If an outcome changes, the model uses preceding context. That is an important property to measure, but it is only the first question.

The harder test compares the history-bearing state against strong current-state inputs on the same supported population. In the retained research, latent-only reset effects could be appreciable while the incremental effect after strong controls was much smaller. History was being represented; useful new anticipation was not thereby established.

Latent trajectory and probe analyses add another check. A representation can organize recurring activity and make clock or volatility accessible without discovering a new predictive mechanism. I used these diagnostics to test explanations for the state rather than assigning economic meaning to a latent coordinate from a visualization alone.

## Evaluate a distribution as a distribution

A forecast interval with a nominal coverage level should be assessed for actual coverage on its stated population, together with its width. A very wide interval can contain many outcomes while offering little precision. Proper distribution scores and likelihood provide additional views, with the support and units stated.

Brier scores evaluate supported event probabilities; empirical CRPS evaluates scalar forecast samples; directional metrics assess sign or classification behavior. These measurements are related to the same future but reward different properties. Improved uncertainty about movement size can coexist with weak direction.

The research also explored alternative future paths. Early scenario references were empirical/hybrid constructions; later native models have distinct learned path machinery. Scenarios must be evaluated for coverage, score, coherence, and support rather than treated as useful because the plotted paths look plausible. The public [synthetic evaluator](https://github.com/abhichkrbrty/EbisRu/blob/main/demo/probabilistic_evaluation.py) makes some general scoring and temporal contracts executable without publishing private predictions.

## Bring the forecast back to a decision

A forecast made at a time is not an instantaneous fill. Delay can consume part of the move it appeared to anticipate. Extending the original endpoint after a delay would change the question. Likewise, midpoint movement, recorded-spread diagnostics, a causally selected contract, and the best alternative found after seeing outcomes are different economic objects.

I kept these distinctions in the research-to-execution boundary. EbisRu has provider-independent data/execution ports, risk and session checks, order-intent identity, journals, positions/order reconciliation, and a PAPER-constrained adapter. A separate virtual shadow runtime has local recorded replay evidence. This infrastructure gives the decision a concrete operating context while keeping research-only assessments separate from accepted execution behavior.

## What I learned from the results

The completed studies showed that a system can learn persistent market state and retain measurable history without adding enough stable future information to justify a stronger model or a trading claim. Some distributional and descriptive results were useful; strong controls, uncertainty, and practical-effect requirements prevented them from being promoted too far.

That changed the next research question. Rather than treating more capacity as the default answer, later work examined information accessibility, observation delivery, matched cross-market context, remaining development, and economic support. Some fixed hypotheses were rejected. Others remained inconclusive because uncertainty or the supported population was insufficient.

The latest retained preparation completed targeted capture on eight additional dates. The corresponding economic comparison remains unscored and the associated execution research paused. That is a data-preparation result with a clear next question, not a completed economic finding.

<a id="review-path"></a>
<a id="what-to-assess"></a>
<a id="resume-use"></a>

## Research and implementation to explore next

[Trishul model and experiment story](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/case-studies/trishul.md) · [Quantitative methodology](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/quantitative-research.md) · [Machine learning](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/machine-learning.md) · [Execution architecture](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/trading-infrastructure.md) · [Synthetic examples](https://github.com/abhichkrbrty/EbisRu/tree/main/demo)

The older [ruru-research](https://github.com/abhichkrbrty/ruru-research) repository contains earlier state-transition summaries and selected artifacts. Academic statistical and NLP projects in the [project index](project-index.md) provide additional background; they have different populations and evidential scope from the current EbisRu research.

<a id="result-boundary"></a>

## Limitations and public scope

The retained later-date studies do not establish independently untouched/prospective directional alpha, profitable live execution, or institutional deployment. Small dependent date populations, missing cross-instrument support, source conditions/corrections, and incomplete execution assumptions constrain interpretation. Displayed best quotes are not full-depth order books or guaranteed fills, and broad survivorship-bias elimination is not established.

Some further fitting remains source-permission gated. No new private training, market acquisition, or broker operation was run for these pages. Raw observations, fitted parameters, private strategy logic, numerical market-derived prediction/economic tables, and restricted charts remain private. The public account reports methods and qualitative decisions, supported by the [evidence map](https://github.com/abhichkrbrty/EbisRu/blob/main/docs/evidence.md); its runnable examples use invented data.
