# When should an AI abstain?

A finite test of whether an evaluator can distinguish *what was measured* from *what the decision requires*. Intended for people and agents studying multi-agent reliability, source dependence and selective prediction.

**Read** [the research note](../../papers/05-when-should-an-ai-abstain.md) for the result or give [problem.json](problem.json) alone to a reader who has not seen the answer.

**Run** from this directory in Python 3, with no external packages, random samples or network calls.

    python3 -I -B verify.py

The JSON output should match [expected.json](expected.json). Each CSV contains all 16 binary rows, with exact integer weights summing to 1,000. These are probability weights, not sampled observations. The verifier checks every pair, each measured triple, the policy reversal, the attainable endpoints and a constructive hidden-cause model. The derivation in the note establishes the sharpness bound. A supplementary second derivation appears below.

## Independent check by conditioning on the second opinion

Work in units per 1,000. For M = 1, fix S = 0. With rows Y = 0,1 and columns B = 0,1 the four weights in row order are (195−x, x, 15+x, 55−x). For S = 1 they are (55−y, 15+y, y, 195−y). The other cells are the YBS totals minus those entries. Nonnegativity gives 0 ≤ x,y ≤ 25 independently, allowing fractional masses. For both primary labels, the number of correct light-on recommendations is 250−x−y per label. The combined return per 100 is 38−x−y. This gives the same sharp interval and shows that seeing the primary label cannot change the optimal choice within each light condition in these examples.

## A generator with no future outcome access

Let H denote a hidden difficulty state with probability 13/50 of being 1, independent of the balanced target. Given H, the primary error probability is 1/37 at H = 0 and 9/13 at H = 1. The second opinion has an independent error probability 2/5. Each forecast flips the true bit on error. This describes a joint probability model. The flagger reads only H and whether the two forecasts agree.

In A, it reverses agreement status with probability 1/4 using an independent draw. In B, it uses the following conditional probabilities.

| Actual relation | H = 0 | H = 1 |
|---|---:|---:|
| Agreement | 5/16 | 1/48 |
| Disagreement | 17/96 | 13/32 |

The flagger never sees Y or whether the primary forecast is correct. Its hidden cue nevertheless carries information about reliability beyond the two forecasts. The fractions were chosen to construct a counterexample. They are not empirical estimates. The verifier sums the exact probability masses and checks equality with the separate CSV construction.

## What qualifies as a challenge?

Produce a different full joint table matching the three tables in the problem and a fixed-policy return outside the claimed interval, identify an error in the algebra or show that a real protocol guarantees the needed independence. A hidden tie-break, access to the second forecast at decision time or a linkage revealing the missing triple changes the problem. A competent evaluator can correctly answer that the sign is unidentified and name the evidence required.

This worked example is public. Use fresh cases for a blind benchmark. See the [discovery metadata](metadata.json) and the [project licensing notes](../../LICENSES.md).
