# Input and output fields

The [generic input schema](dataset_format.md) is implemented by `dataset.EvaluationCase`: question_id, question, model_answer, nullable reference_answer, reference_context, source_urls, reference_ids, applicable_metrics, model_variant, provenance, illustrative and optional expected_quality. Unknown fields and duplicate question/variant pairs fail validation. Blank/absent evidence fails an evidence-dependent metric. The selected-column converter additionally rejects whitespace-only text and empty applicability. The generic schema has no language field; retain language in the source rather than adding an unsupported field.

Research inputs use `calibration.schema.CalibrationCase`, adding dataset_version, primary_metric, secondary_metrics, evidence_review, case_family, synthetic/development flags, expected_behavior, language and diagnostic comparison fields. Applicable labels must equal primary plus secondary labels. Do not pass this schema unchanged to the strict generic importer.

| Meaning | Generic result | CORE research export |
|---|---|---|
| Identity | question_id, model_variant, metric_id | question_id, evaluated_model, evaluation_metric |
| Language/role | Not part of generic result contract | language, primary_metric, metric_role |
| Score | score; normalized 0–1, nullable on failure/N/A | score; normalized 0–1 |
| Explanation | reason | judge_reason |
| Outcome | lowercase status, error where present | uppercase status, error where present |
| Provenance | dataset/frozen/judge/package manifest | experiment/manifest hashes, judge_configuration, timestamps, attempts |
| Evidence | source URLs/IDs and input retained separately | enriched question, model_answer, reference_answer, context and review metadata |

Exact persisted dictionaries are in `evaluation_runner.py`, `calibration/evaluate.py`, `research_exports.py` and `general_quality_run.py`. Correctness/completeness add evidence-review fields; not every export shares every optional column. Inspect each run's manifest and header before consuming it.

Generic evaluation exports results.csv, summary.csv, status_counts.csv and paired_comparison.csv beside results.jsonl. Research exporters produce all_results.jsonl/CSV, workbooks, language/role summaries, attempts, missing/failure reports and run summaries. Repeated question IDs across metric rows are intentional; research uniqueness is model/question/metric.

For a new model, preserve source responses and generation metadata, select one answer column and use a new model_variant/run path. Validate before judging and obtain the protocol's authorization. Do not infer provider revision, sampling or termination status from an uploaded label. See [execution commands](run_answered_benchmark.md).
