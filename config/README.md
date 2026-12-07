# Evaluation configuration

| Path | Role |
|---|---|
| `final/2026-11-03-v1/metrics_final.json` | Exact original seven-metric configuration: 42 steps, 35 bands |
| `evaluator/` | Fixed v2 interpretation and approved experimental execution defaults |
| `research/<run_id>/` | Frozen CORE experiment and genuine execution-permission records |
| `general_answer_quality/2026-11-07-user-v1/` | Exact two-metric extraction and separately versioned experiment/permission |
| `frozen/` | Generic evaluator's genuinely human-approved YAMLs; no approval is bundled |
| `metric_definitions.yaml`, `rubric_drafts.yaml` | Historical review-workbook definitions; not replacements for the research JSON |

Do not edit historical manifests or authoritative steps/bands to make a run start. Execution permission is not calibration or team/scientific approval. Source-code and input-path hashes are intentionally checked on resume.

The latest supplied-answer experiment uses `research/four_model_upload_20261113_v2/`; its `preflight.json` describes the pre-upload state, while the final plans, queue, execution records and saved result exports establish subsequent execution. Preserve these records rather than changing historical status fields. `four_model_upload_20261113_v1/` is earlier preparation history. Loose malformed CAN-Bench downloads remain local and ignored; see [import integrity status](../docs/canbench_import_status.md).
