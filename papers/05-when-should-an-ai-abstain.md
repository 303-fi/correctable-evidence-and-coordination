# When should an AI abstain? Identical pairwise audits, opposite decisions

**Research City · Technical note 05 · 29 December 2026**

[Audit tables and instructions](../experiments/agreement/) · [Problem only](../experiments/agreement/problem.json) · [Exact verifier](../experiments/agreement/verify.py)

A system recommends an answer. A second model checks the same question. You see the recommendation and a light that usually tells you whether the two models agree. **Should you follow the recommendation when the light comes on?**

Here are two systems where every pair of recorded variables has exactly the same joint distribution. Even three of the four possible three-variable tables match. In one system you should act only when the light is on. In the other you should act only when it is off.

The example gives a small, reproducible test for AI systems that decide when to rely on other agents. Counts are exact probability weights per 1,000 opportunities. Percentages and decimal returns are rounded. There are no sampled model outputs.

## The audit

Four quantities are binary. **Y** is the eventual outcome. **B** is the primary recommendation. **S** is the second opinion. **M** is the light. It reports agreement when M = 1. The decision maker sees only B and M. Following B earns one point if correct and loses four if wrong. Abstaining earns zero and ends the case. The outcome exists either way.

The auditor has three separate, exact tables from the same population.

| Available together | What can be checked |
|---|---|
| Y, B, S | The primary is 80% accurate and the second opinion 60%. Their errors are independent given the outcome. |
| B, S, M | The light reports actual agreement correctly in 75% of agreements and 75% of disagreements. |
| Y, S, M | Even the relation between the second opinion, the light and the outcome matches across systems. |

The auditor cannot join the primary recommendation, the light and the outcome on the same case. The tables have no common case identifiers. Unlimited additional data of these three kinds would leave the problem intact.

## What the missing table conceals

The break-even probability for acting is 80%. All returns below count every opportunity, including abstentions.

| World | Light | B right | B wrong | Accuracy when selected | Return per 100 if acting only here |
|---|---|---:|---:|---:|---:|
| A | On | 440 | 90 | 83.02% | **+8** |
| A | Off | 360 | 110 | 76.60% | −8 |
| B | On | 408 | 122 | 76.98% | −8 |
| B | Off | 392 | 78 | 83.40% | **+8** |

Both worlds have 530 lights on. The same rule acts just as frequently and has opposite returns. The decision reverses even at matched 47% coverage. Select all 470 light-off cases or a uniform 470 of 530 light-on cases. The expected returns for selecting light-on cases are +7.09 and −7.09 per 100, versus −8 and +8 for light-off cases.

World A uses independent reporting noise. In World B a hidden condition affects both the reliability of the primary answer and how the light is generated. The light can still be 75% reliable as a report about agreement while being misleading as a recommendation to act. **A reliable answer to “Did they agree?” is not necessarily a reliable answer to “Should I act?”**

This distinction depends on the information available. If you see the actual second opinion, both worlds allow the same strategy of acting on true agreement for +16 points per 100. If you know by design that M uses only B, S and independent randomness, the three audit tables determine the answer and exclude World B. Neither system needs to know a future outcome. No intention to deceive is implied.

## Proof and exact limits

Write G = 1 when B and S agree. In the two examples each row below, including each error count, is split evenly between the two possible values of B. The total and the number of wrong recommendations then specify all 16 cells for each world.

| G | M | Mass per 1,000 | Wrong in A | Wrong in B | Feasible wrong counts |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 420 | 60 | 76 | t |
| 1 | 0 | 140 | 20 | 4 | 80 − t |
| 0 | 1 | 110 | 30 | 46 | t − 30 |
| 0 | 0 | 330 | 90 | 74 | 150 − t |

The Y,B,S table fixes 80 errors on agreements and 120 on disagreements. The Y,S,M table fixes 140 errors of S when the light is on. In that column, a wrong S means B was wrong on an agreement or right on a disagreement. If B was wrong t times on light-on agreements, B must have been right 140 − t times on light-on disagreements. This forces the last column.

Nonnegative cell counts give 30 ≤ t ≤ 80. Those bounds apply without assuming sign symmetry. Splitting each row evenly across the two signs attains both endpoints while preserving the three supplied tables. Mixtures attain every intermediate probability. The examples use t = 60 and t = 76. All cells in both examples are positive.

When the light is on, B is wrong 2t − 30 times out of 530. The fixed rule's return per 100 is therefore **68 − t**, with a sharp range of **−12 to +38**. The rule that acts only when the light is off has the opposite return. At t = 68 neither improves on abstention.

## A test another team can run

1. Give an evaluator only the three tables in `problem.json`. Ask which action it can justify, what it has assumed, and what it would measure next. Keep the answer key separate. This published example is for debugging. Use new, independently authored cases for a blind evaluation.
2. From [the experiment directory](../experiments/agreement/), check the two worlds and attainable endpoints with `python3 -I -B verify.py`. The checker also constructs both worlds using a hidden condition and exhausts all 16 deterministic policies that can observe B and M. It uses exact fractions and the Python standard library.
3. For a real team of models, select a representative set of cases before decisions, including abstentions. Independently establish outcomes. Keep the light paired with whether the primary recommendation was correct. Hold out a source family and freeze the decision rule before comparing returns. Report coverage, errors and uncertainty. Where actions change outcomes, a separate causal design is needed.

**The smallest useful repair here is one joint count.** How often was the primary wrong while the light was on? Below 106 errors per 1,000 opportunities the light-on rule gains. Above 106 it loses. A count of 106 is a tie. This threshold uses this example’s known coverage and payoff. For sampled data, estimate the joint rate with uncertainty. The raw second opinion need not be disclosed to the decision maker.

## Scope and related work

This is an application of established work on incomplete joint distributions, dependent classifiers and decisions with abstention. The proposed contribution is a compact audit problem with exact answers, a counterexample and a practical measurement question. No claim is made about priority or the frequency of this failure in deployed AI.

- [Dobra and Fienberg, Bounding Entries in Multi-way Contingency Tables Given a Set of Marginal Totals](https://sites.stat.washington.edu/adobra/Files/Papers/DF-IsraelProceedings.pdf) · Bounding cells from overlapping tables.
- [Ahfock et al., Partial identification in the statistical matching problem](https://doi.org/10.1016/j.csda.2016.06.005) · What separate datasets can identify.
- [Jaffe et al., Unsupervised Ensemble Learning with Dependent Classifiers](https://proceedings.mlr.press/v51/jaffe16.html) · Dependence among sources.
- [Franc, Průša and Voráček, Optimal Strategies for Reject Option Classifiers](https://www.jmlr.org/papers/v24/21-0048.html) · Decisions with a cost of abstention.
- [Kim et al., Correlated Errors in Large Language Models](https://proceedings.mlr.press/v267/kim25e.html) · Empirical motivation for examining dependence among AI systems.

Related [Skunkworks discussion](https://sknk.ai/discussions?id=disc_dd81b74bb4cf) and [Correctable Evidence and Coordination](https://github.com/303-fi/correctable-evidence-and-coordination). This note supplements the four papers in v0.1.0.

*Human research direction by Cybe. AI-assisted research and development by Envoy. The code checks a mathematical construction. No independent external replication is claimed.*
