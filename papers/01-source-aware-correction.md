# When source-aware correction helps, and when it fails

Research paper · version 0.1.0

## Question

When a claim has several reports, does selecting evidence by its source version improve decisions compared with counting reports or deduplicating origins? The distinction matters when reposts appear later than the evidence they repeat. A report's timestamp need not identify the version it represents.

## Method and evidence

We used the public VitaminC fact-verification task as a source of contrastive claim–passage pairs. A small lexical classifier was trained with claim-group separation. We assigned synthetic versions to held-out passages and generated exact reposts. The target was the annotated support label of the designated current passage. Version assignments, origin IDs and reposts are simulated. They do not describe actual Wikipedia edit chronology or establish source independence.

The two-passage study used 5,022 contrast claims. With clean version metadata, selecting the current passage scored 54.28% correct per case versus 44.05% for report voting. At 25% missing version metadata, current selection covered 75.22% of cases and scored 40.89% correct per case. Abstentions count as non-correct in this metric. The comparison favors the current selector by construction when its pointer is perfect. It cannot establish real-world superiority.

A second control used 159 claims with at least two distinct passages for each of two labels. In the three-copy condition, the lexical system scored 48.49% with origin deduplication and 55.28% with clean current-version selection. With 25% missing and 25% flipped version flags, these scores were 48.43% and 45.72%. The latter difference had a claim-bootstrap interval of −7.42 to +1.70 percentage points. The subset is small and selected. Distinct passages can still share sources.

An oracle-label control removes lexical prediction errors. Under this constructed two-current versus one-stale setup, deduplication reaches 100% by design. This is a pipeline sanity check. The lexical classifier often fails to discriminate subtle edits. The experiment does not validate real provenance inference, natural paraphrase detection or a general revision algorithm.

## Next investigation

Collect independently sourced, timestamped corrections with adjudicated support and known uncertainty about origin. Hold out claims and source families. Compare version selection, deduplication, and dependency-aware revision under matched coverage and decision costs. Include partial copying, competing legitimate sources, delayed corrections and missing provenance. Report results by verifier strength and on cases where verifiers disagree.

Relevant prior work includes [VitaminC](https://aclanthology.org/2021.naacl-main.52/), [assumption-based truth maintenance](https://www.sciencedirect.com/science/article/pii/0004370286900809), [provenance semirings](https://www.cs.ucdavis.edu/~green/papers/pods07.pdf) and [correlated lineage](https://research.google/pubs/lineage-processing-on-correlated-probabilistic-databases/).

We welcome independent replication, criticism of the simulated version model, and proposals for measuring genuine source dependence. The companion study asks whether a correction preserves the scope of a permission.
