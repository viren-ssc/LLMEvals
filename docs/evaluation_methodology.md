# Recorded evaluation methodology

This handover describes the actual fixed-JSON **v2** scoring path, not the earlier proposal-generation or generic approved-YAML pathway. The authoritative seven-metric artifact is [2026-11-03-v1](../config/final/2026-11-03-v1/metrics_final.json), SHA-256 `bb9889807b7babc8feed6a97ddd0c12c0fa334627e5d295017167fbd0a767cb2`. It retains 42 steps and 35 bands. Its own status is proposed for team review/calibration. No empirical or team approval is inferred.

## Execution trace

1. `hpc_ingestion.py` validates benchmark rows and joins already-generated responses by question/model. The converter in `scripts/prepare_answered_dataset.py` selects one answer column for the generic schema. It never generates answers.
2. Recorded CORE runs load `CalibrationCase` records, including language, primary/secondary assignments and evidence-review attestations. `research_run.prepare` checks 756 questions, 404 EN/352 FR and exactly 1,814 tasks, preserving answer strings and evidence. These historical checks are intentionally stricter than the generic importer.
3. `research_run.py` checks the plan, execution permission, rubric/template/input/software hashes and protected pilot artifacts. `concurrent_research.py` executes the concurrent manifests; `calibration/evaluate.py` scores and checkpoints individual metric tasks.
4. `calibration/factory.py:make_final_metric` constructs a fresh DeepEval GEval with fixed steps, fixed bands and the custom judge adapter. No scoring-time step generation occurs. DeepEval 4.3.2 supplies its score/reason template. The factory appends exact criteria, exclusions, data/evidence instructions and [v2 interpretation](../config/evaluator/scoring_interpretation_v2.txt).
5. `judge_adapter.py` delegates to `api_client.Gateway`. The request uses one user-role message and the resolved `gpt-oss-120b` judge. The adapter provides no logprob capability; the custom-model schema fallback is used. Temperature/top_p/seed are not fixed; server defaults and deployed weights are not independently established.
6. DeepEval returns its normalized score; `normalized_score` validates finiteness and 0–1 bounds without clipping or a second division. Records retain score, explanation, status, timestamps, model/question/metric identity and configuration. Runtime checkpoints/raw requests remain outside Git.
7. `research_exports.py` produces per-metric, model, language and role summaries plus workbooks. Later report scripts read saved scores only. They do not rescore answers.

## Evidence and bilingual judging

This is **not uniformly reference-free**. M1/M4 use INPUT and ACTUAL_OUTPUT only. M2/M3/M5/M6/M7 also require EXPECTED_OUTPUT and CONTEXT. References are independently supplied benchmark material, never another model's response; URLs are provenance, not a browsing instruction. Evidence is judge-side material, not asserted to have been supplied during answer generation. Factual readiness relies on imported attestations, not newly established factual verification.

English and French use the same fixed metric definitions and judge. Language is retained for subgroup summaries, with 404 English and 352 French questions; these are not proven matched translations. Bilingual validity has not been established by human calibration.

For the four-model upload, historical CORE context was restored for 168 questions per model (672 rows) to keep judging evidence consistent. The original upload and validation manifest preserve the differing context; answer strings were unchanged. See [latest results](latest_results.md).

## Parsing, failures and retries

`parse_structured` accepts JSON, including a fenced JSON envelope, through the requested Pydantic schema. Empty/malformed outputs fail validation. Explicit unsupported-schema responses can switch transport from json_schema to locally validated JSON; authentication failures do not trigger that fallback. Up to three validation attempts can each use up to three transient HTTP attempts. Timeout is 180 seconds. HTTP 401/403 stops authentication retries; 429/5xx/network failures have bounded backoff, with Retry-After waits above 60 seconds deferred to later resume. Recorded plans also define task pacing and consecutive-failure stops.

Missing/empty responses, duplicate identities, mismatched evidence and unknown metric labels are rejected or marked unready by the relevant importer. Failed/N/A/unscored tasks are null/status outcomes, not zero. Check counts and missing/failure exports before describing completion. Resume requires the same inputs/configuration and successful task checkpoints; reporting exports alone are insufficient. The generic runner uses lowercase statuses; CORE exports use uppercase SUCCESS and related research statuses. Do not merge them without an explicit mapping.

## Aggregation and uncertainty

Report each metric separately over successful assigned tasks. The mean is `sum(successful scores) / number of successful scores`, accompanied by coverage, median, sample standard deviation and language/primary-secondary groups. Primary and secondary assignments are explicit benchmark labels. There is **no approved composite Canadian-ness score, metric weighting or pass/fail threshold**. Seven overlapping constructs and unequal denominators preclude treating an unweighted average as an approved ranking.

The generic exporter uses paired `base`/`fine_tuned` questions, 5,000 bootstrap resamples and seed 2026 with at least ten valid pairs. The November 16 saved reports separately use 10,000 question resamples, seed 20261116. Preserve each report's own method; neither quantifies judge repeatability, reference truth or uncertainty from clustered questions. Do not apply a new aggregation method to historical results without versioning and labelling it.

## Separate workflows

The two additional [correctness/completeness definitions](../config/general_answer_quality/2026-11-07-user-v1/metrics_extracted.json) are separately versioned, six steps/five bands each, and cover every answer. They are not replacements for M6/M7. `general_quality_run.py` uses an evidence-review schema extension. Earlier generated proposals, pilot scores, verification pipelines and YAML freezing are development/history, not the recorded v2 scorer. NRC CAN-Bench is a separate protocol; see [import status](canbench_import_status.md).

## Reproduction contract

Preserve dataset bytes and IDs, exact response strings, references, applicability, language, steps/bands, factory and interpretation hashes, judge deployment, package versions, concurrency, pacing and missing-data policy. A new input, judge, prompt, definition or policy needs a new version/run ID and documented authorization. Keep original manifests immutable. Historical remote defaults and missing generation metadata limit exact repeatability even with matching source. See [run guide](run_answered_benchmark.md) and [handover](handover/README.md).
