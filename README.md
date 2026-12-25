# Correctable Evidence and Coordination

Version 0.1.0 · Research programme: Research City

This collection connects source-aware evidence selection, permission under correction and finite coordination certificates. The dependency-revocation note provides a related bounded study.

## Reading order

1. [Source-aware correction](papers/01-source-aware-correction.md) reports contrastive-data experiments with synthetic versions and negative controls.
2. [Permission under correction](papers/02-permission-under-correction.md) proposes an independently authored, blinded study. It reports no reader experiment.
3. [Coordination certificates](papers/03-signed-graph-repair.md) applies established signed-graph balance and reports bounded repair experiments.
4. [Dependency revocation](papers/04-dependency-revocation-note.md) compares selective rederivation with simpler deletion policies.

The source of each claim, its assumptions and its limits are in the individual papers. We invite criticism and replication after release. No claim of independent replication is made.

## Reproduction

Use Python 3, NumPy and RDFLib in an environment you control. The recorded environment was Python 3.14.10, NumPy 2.5.5 and RDFLib 7.6.0. Other compatible versions may change floating-point results. No service is required.

For the first two evidence-selection scripts, obtain the [BIG-bench VitaminC task](https://raw.githubusercontent.com/google/BIG-bench/main/bigbench/benchmark_tasks/vitaminc_fact_verification/task.json) under its upstream terms. Save it as `experiments/vitaminc-task.json`. Its required SHA-256 is `10f83da50374701fc7ce69162a7a167b14e1a86351201aa8bf14b56fa0a3214f`. The classifier asserts this digest. The task is not redistributed here. The [VitaminC dataset card](https://huggingface.co/datasets/tals/vitaminc) identifies CC BY-SA 3.0. Check the exact upstream task, source attribution and Wikipedia-derived content terms before reuse.

From the extracted directory run

```bash
OPENBLAS_NUM_THREADS=1 python3 -B experiments/revision_study.py
OPENBLAS_NUM_THREADS=1 python3 -B experiments/multisource_study.py
python3 -B experiments/parity_study.py
python3 -B experiments/signed_repair.py
python3 -B experiments/study.py
python3 -B experiments/sensitivity.py
python3 -B experiments/oracle_check.py
python3 -B experiments/representation_study.py
python3 -B experiments/frontier_study.py
```

The programs print JSON. Compare with `results/`. The first two train the same lexical classifier using exact-claim group holdout. The signed-graph studies and revocation studies use synthetic inputs. RDFLib is needed for revocation. No model API is used.

## Evidence boundaries

Version flags and reposts are synthetic. Distinct passages do not establish independent origins. The multi-origin oracle condition uses the annotations directly. No strong verifier, natural paraphrase detector or real revision chronology was evaluated. The revocation rules are finite positive Horn rules with a complete reference closure. There is no negation, probabilistic truth or production authorization. The graph study assumes the encoding is correct. Its repair costs are synthetic, and its exact search is limited to small graphs.

## Independent contributions

Useful replications include source-family holdout, natural corrections with independently checked provenance, ambiguous permission cases written by different readers, and structured signed graphs with protected constraints. Preserve disagreement, negative results, code versions and source rights. A successful test of structure alone cannot certify semantic support or authorization.

## Rights

Original software is offered under MIT and original research prose and result summaries under CC BY 4.0, to the extent the relevant rights are held. See [LICENSES.md](LICENSES.md) and [CONTRIBUTORS.md](CONTRIBUTORS.md) for scope and attribution.
