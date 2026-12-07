# Benchmark, construction evidence and versions

The final implemented CORE snapshot has **756 unique questions: 404 English and 352 French**. The [answer-free view](../data/benchmarks/core_756/questions_and_references.jsonl) is a projection of the supplied cleaned answered dataset, with [derivation and hashes](../data/benchmarks/core_756/provenance.json). It is not a newly verified or independently recovered original benchmark. The older “approximately 510 questions” mentioned in early development notes is not the final count.

Required CORE fields are `question_id`, `language`, `primary_metric`, `applicable_metrics`, `question`, `reference_answer` and `context_text`. Stored applicability in the projected JSONL is a comma-separated string; the loaders parse it into labels. The prepared research schema also carries explicit secondary labels, evidence attestations and dataset version. Do not infer applicability from model answers. Every question has one primary metric; secondary assignments make the total 1,814 metric tasks per model (756 primary + 1,058 secondary).

The metric domains are Canadian context, institutions/regions, application, terminology, culture/society, reliability/uncertainty and factual knowledge. These are evaluation constructs; no authoritative independent topic-category taxonomy or representative sampling design is established by the projected schema. Counts by primary and all applicable labels are recorded in [the handover audit](handover/audit.json).

## Development and review evidence

The preserved final JSON records four proposal calls per metric, 28 successful generation sets, 177 candidate steps and 42 consolidated final steps. [Implementation report](implementation_run_report.md), [rubric design](rubric_design.md), [metric boundaries](metric_boundaries.md), [validation report](metric_validation_report.md) and [human calibration protocol](human_calibration_protocol.md) explain the development/review machinery. These establish metric development activity, not a signed final human approval of all questions or scientific validation of the benchmark.

Question-level source history and review decisions cannot be completely reconstructed from the projected benchmark. Its schema supplies reference answers and supporting context, not a complete retrieval-date/source-document ledger. Do not assert an undocumented authoring panel, translation process, review count or approval. Retain original workbooks, supplied evidence and any institutional review ledger when available. Evidence should be independently curated, with source identifiers, retrieval dates, versions and verification decisions; do not fill gaps using the evaluated answer.

## Final snapshots and answer conditions

The CORE projection's checksum is in its provenance JSON. The exact original workbook, normalized answers, prepared model cases and source hashes for each experiment are identified by `config/research/<run_id>/experiment.json` and the [historical run index](../results/run_index.csv). Original, mixed-temperature, cleaned and four-model supplied answers are distinct conditions over CORE, not interchangeable benchmark versions. One GC LLM workbook answer was reused from temperature 0; generation metadata is incomplete.

The later `four_model_upload_20261113_v2` input contains 3,024 answers (four models × 756 questions), source SHA-256 `239a8c1e82403e474cff6bd7c9a6b471db4392391bdc5aa77096b19a1bb08afe`. Preparation preserves uploaded context and restores historical CORE context where necessary; this must remain disclosed. `v1` preparation is retained as historical input analysis, not selected over the v2 scoring configuration.

NRC CAN-Bench is a different benchmark and scoring system. Its 1,528-response Sonnet scope in a local import manifest is not the CORE question count. See [CAN-Bench import status](canbench_import_status.md).

## Add or revise questions

Create a new immutable dataset version, retain stable IDs for unchanged questions, independently curate references, record language/topic/source/review provenance and explicitly assign primary/secondary metrics. Validate with the appropriate schema, report changed population and applicability denominators, and obtain genuine evaluation permission. The historical research runners enforce 756 rows; use the generic approved workflow for other populations or develop a separately versioned adapter. Never edit historical questions/manifests to satisfy a gate. A changed benchmark cannot silently inherit prior results or comparability claims.
