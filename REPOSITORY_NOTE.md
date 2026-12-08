# Public release for thesis version 16

Code, frozen protocols, cached model responses and results for the MS thesis
*Beyond Exact Match: A Trustworthy Evaluation Framework for Generative AI in U.S. HTS Code Classification*
(Prathippa Devi, November 2026). Start with `README.md` and `RUNBOOK.md`.

This repository is the `code/` folder of the thesis archive `MS_thesis_code_results_v16.zip`, with the final-revision additions listed in `CHANGELOG.md` (v19 and thesis-final). One kind of file is left out:

- `data/`: downloaded datasets and the 2026 HTSUS Revision 22 export. Sources, revisions and checksums are in Appendix B.5 of the thesis. Scripts that need them (`analysis/posthoc_v16.py`, `analysis/verify_v10.py`, `analysis/supplementary.py`, the schedule policies in `analysis/product_routing.py`) will not run until the files are restored under `data/`.

The follow-up's request and budget ledgers (`results/prospective_budget/eur_budget.sqlite`, `results/prospective_v8/requests.sqlite`, `results/prospective_v8a/requests.sqlite`) are included so that `analysis/verify_v10.py` can check them; they hold request metadata and amounts, not credentials.

The unit tests need no data: `python -m pytest -q` (179 tests). `analysis/posthoc_v19.py` (thesis Table 3.2, Figure 3.2 and Table 4.10) also reads only `results/`.

ECE convention. Every ECE value and reliability diagram in the thesis uses consistent bin edges (`analysis/ece_bins.py`), as do `results/<study>/posthoc/`, `results/supplementary.json` and `results/thesis_claims.md`. The frozen `calibration.py` builds its edges by floating-point steps, so 0.30, 0.60 and 0.70 fall in the bin below; its values remain only in the sealed `calibration.json` and `report/study_report.md` of each study, as the record of the original run.

No API keys are included, and none are needed to recompute results from the stored responses.
Benchmark text in `results/` comes from ATLAS (CROSS rulings mirror, Apache-2.0) and HSCodeComp (Apache-2.0); CROSS rulings are published by U.S. Customs and Border Protection.
