# Enhancement notes

This release delivers actual files, not an assertion that a GitHub repository has been modified.

- Added `pipeline.py` and a real CLI for prepare, evidence, generate, metrics, calibrate, route, judge, human export/import and report.
- Added split-qualified identifiers, explicit multi-code exclusions, input manifests and cross-split checks.
- Kept gold labels/reasoning out of generation inputs.
- Added sourced TF-IDF evidence retrieval with fail-closed source-ruling checks.
- Added provider-specific settings, response metadata and a persistent SQLite call budget.
- Added configuration-safe caching, raw attempt histories and forced escalation for unusable predictions.
- Preserved 2/4/6/8/10 hierarchy scoring; tightened malformed-code and numeric validation.
- Added constrained non-decreasing logistic calibration; explicit method choice and fitted-state exports.
- Added deterministic ties, whole-tie-group deployment thresholds and product-cluster pooled bootstrap.
- Added per-model routing controls and separate valid-pool/all-prediction denominators.
- Added repeated-judge abstention and full valid-run accounting.
- Added blinded distinct-product human sampling, import completeness checks and agreement diagnostics.
- Added persisted-result Markdown/CSV reporting without synthetic fallback.
- Added regression and mocked integration tests. See the actual test log/status rather than previous chat test-count assertions.

No changes have been pushed to your repository. No provider requests or actual benchmark experiments were run in preparing this release. Model IDs remain user-configured and unverified.

## thesis-final (7 December 2026)

One ECE convention throughout, so the thesis tables, Figure 4.3 and this repository reproduce the same values.

- Added `analysis/ece_bins.py`: ECE, reliability curves, the bootstrap interval and the reliability diagram with consistent bin edges (every bin [lo, hi), 1.0 in the top bin). It gives the same values as `ece_consistent` in `analysis/posthoc_v16.py`.
- `analysis/posthoc.py` and `analysis/supplementary.py` now take ECE and the reliability diagrams from `analysis/ece_bins.py`. Brier scores are unchanged.
- Regenerated `results/{main_v1,oss_v1,hscc_v1}/posthoc/` (posthoc.json, summary.md, rq2_reliability_{A,B}.png). Only ECE entries change: Claude's raw ECE is 0.202 on ATLAS (was 0.188) and 0.181 on HSCodeComp (was 0.184); several bootstrap intervals move in the third decimal.
- Regenerated the `calibration_change` section of `results/supplementary.json` for the three studies with `paired_calibration_change()` from the updated script. The rest of the file depends on the 2026 HTSUS export, does not involve ECE and is unchanged.
- `analysis/thesis_claims.py`: added C25 (ECE raw and calibrated as printed in Tables 4.3, 4.6 and 4.7) and C26 (their paired intervals). 31 of 31 checks pass.
- Added `tests/test_ece_bins.py` (7 tests); 179 tests pass.
- Not changed: the frozen top-level modules, including `calibration.py`, and every sealed stage file. `results/<study>/calibration.json` and `results/<study>/report/study_report.md` therefore keep the original floating-point-edge ECE (for example 0.188 for Claude on ATLAS) as the audit trail of the original run. Pilot and follow-up outputs are also unchanged; the thesis reports no ECE from them.

## v19 (29 November 2026)

- Added `analysis/posthoc_v19.py` and its outputs `results/posthoc_v19/results.json` and `results/posthoc_v19/fig3_2_sections.png`: descriptive statistics of the ATLAS and HSCodeComp splits (thesis Table 3.2 and Figure 3.2) and chapter-level wrong-chapter patterns (thesis Table 4.10). Reads stored scored predictions only; no model calls and no `data/` files.
- Published the follow-up request and budget ledgers so that `analysis/verify_v10.py` can run once `data/` is restored.
- Corrected the appendix reference in `REPOSITORY_NOTE.md` (Appendix B.5) and the provider list in `README.md`.
- No frozen top-level module, test or earlier result file was changed; 172 tests pass.

## v16 (9 November 2026)

- Added `analysis/posthoc_v16.py`, `tests/test_posthoc_v16.py` and `results/posthoc_v16/results.json`: ECE bin-edge sensitivity, RQ3 verdicts by provision type, follow-up combined versus schedule-only interval. Offline; no model calls.
- No frozen top-level module and no earlier result file was changed, so every study's stored source hashes still match.
- Updated `TEST_STATUS.md` and `TEST_RESULT.txt` to the current 172-test run.
