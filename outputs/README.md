# Canonical evaluation artifacts

For a readable starting point, open the [four-experiment results index](../results/README.md).

| Folder | Purpose |
|---|---|
| `evaluations/<run_id>/` | Complete scores, explanations, workbooks and metric checkpoints |
| `comparisons/` | Side-by-side model/condition comparison tables and workbooks |
| `queues/general_quality_cleaned_20261107_v1/` | Combined three-model correctness/completeness results |
| Other `queues/` | Completed orchestration records and combined CORE exports |
| `calibration/`, `pilot/`, `generations/`, `consolidated/` | Historical development/approval evidence retained where bound by manifests |
| `archives/` | Compact report archive, if present; canonical unpacked outputs remain authoritative |

## Inside a completed run

Start with **`full_results.xlsx`**, **`all_results.jsonl` / `all_results.csv`** and **`full_run_report.md`**. Individual records preserve question, selected response, reference evidence, metric, score and judge reasoning. Summary/failure/retry files make reporting easier.

`records/` holds immutable metric attempts used for resume; `raw/` preserves judge responses; `sessions/` preserves request accounting. These are canonical records, not disposable caches. Some byte-identical worker copies can be removed without changing these canonical records.

Historical paths remain because locked manifests and existing commands refer to them. Results indexes link here rather than creating another large copy. **All results are AI-provisional, pending calibration.**

## GitHub and cloned repositories

The final per-run Excel, CSV, JSONL and reports, plus selected combined comparison exports, are explicitly included in Git. Their inventory and hashes are in `config/repository/final_exports.json`. Other runtime files remain local/ignored. GitHub may not preview large CSV/JSONL files or Excel workbooks: open the file page and use **Download raw file**. A clone provides the actual files without relying on GitHub's preview.

Final exports are sufficient for analysis, but not for checkpoint resume. Keep the original local runtime/checkpoint bundle separately if you need to resume/revalidate a historical experiment.
## Later four-model exports

The final handover additionally includes explicitly allowlisted November 13 v2 model/phase scoring exports and November 16 reports. Start with [latest results](../docs/latest_results.md). Exact original report manifests and dependencies are retained; raw/checkpoint folders remain ignored. Report exports do not constitute a historical resume bundle.

