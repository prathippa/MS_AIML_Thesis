# MS thesis: evaluating AI tariff-code predictions

**Prathippa Devi · MSc Data Science · December 2026**

Code and saved results for *Beyond Exact Match: A Trustworthy Evaluation Framework for Generative AI in U.S. HTS Code Classification*.

This study checks four aspects of AI-generated U.S. tariff codes: exact correctness, the level where an error begins, confidence reliability, and support from tariff evidence. It evaluates model predictions; it does not train a classifier or establish safe automated customs classification.

## Results

| Study / output | Location |
|---|---|
| Main ATLAS comparison | [`results/main_v1/`](results/main_v1/) |
| HSCodeComp comparison | [`results/hscc_v1/`](results/hscc_v1/) |
| Open-weight comparison | [`results/oss_v1/`](results/oss_v1/) |
| Reserved-product follow-up | [`results/prospective_v8a/product_analysis/`](results/prospective_v8a/product_analysis/) |
| Thesis claim checks | [`results/thesis_claims.md`](results/thesis_claims.md) |
| Descriptive statistics and error patterns | [`results/posthoc_v19/`](results/posthoc_v19/) |

## Main findings

- Higher full-code accuracy did not mean fewer wrong-chapter errors in the main comparison.
- Calibration improved confidence reliability, but routing benefits were limited to the open-weight comparison, where a simple model-priority baseline performed similarly.
- The follow-up reduced selected full-code errors while highlighting a severity trade-off and a simpler schedule-only alternative.
- The evidence evaluator was repeatable, but lacked independent customs-expert validation.

These are benchmark findings, not measurements of duty losses, reviewer time or deployment safety.

## Check the saved results

Use Python 3.10 or later, from the repository root:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
python analysis/thesis_claims.py
```

The tests and headline claim checks use saved outputs and do not call paid model APIs. Some additional analyses require separately downloaded datasets and the audited tariff schedule; see the [detailed reproduction guide](docs/REPRODUCTION_GUIDE.md), [runbook](RUNBOOK.md) and [repository note](REPOSITORY_NOTE.md). Do not rerun paid generation without configuring your own credentials and budget.

## Datasets and rights

- [ATLAS / CROSS rulings mirror](https://huggingface.co/datasets/Dayanand314Krishna/cross_rulings_hts_dataset_for_tariffs)
- [HSCodeComp](https://huggingface.co/datasets/ATH-MaaS/HSCodeComp)

The dataset repositories identify Apache-2.0 licences. Retain the applicable source notices and dataset terms. CROSS rulings originate from U.S. Customs and Border Protection. Downloaded dataset and tariff-schedule files are not included under `data/`; recorded revisions and checksums are documented in the thesis.

## Snapshot and reproducibility

This repository is one final submission snapshot. Development history remains in the [original repository](https://github.com/prathippa/MS_AIML_Thesis_public). See [SNAPSHOT.md](SNAPSHOT.md) for the source revision and [snapshot_checksums.json](snapshot_checksums.json) for file hashes. Saved predictions, research code, frozen protocols and existing results are preserved unchanged. The original, longer README is retained in `docs/REPRODUCTION_GUIDE.md`; older release notes describe their historical versions.
