# Canadian-ness LLM evaluation

**Judge already-generated model answers for Canadian knowledge, context and language.** This is the response-evaluation part of the Government of Canada LLM initiative described in the project handover. It separates answer generation from judging so teammates can compare supplied answers under a recorded protocol.

**756 questions · 404 English / 352 French · 7 Canadian-ness metrics · DeepEval 4.3.2 · gpt-oss-120b judge**

**Start here:** [Latest results](docs/latest_results.md) · [Detailed three-model report](outputs/reports/three_models_nine_metrics_20261116/detailed_evaluation_report.md) · [Grok and four-model report](outputs/reports/grok_nine_metrics_20261116/grok_detailed_report.md) · [Methodology](docs/evaluation_methodology.md) · [Final handover](docs/handover/README.md)

The comprehensive final initiative/co-op report was **not identified** in the inspected files. The linked evaluation reports are available evidence; they are not presented as that missing report. Its institutional location remains a handover item.

## Purpose and scope

Canadian responses need to reflect federal, provincial, territorial, regional, Indigenous, linguistic and cultural contexts. Generic fluency alone does not establish that an answer identifies the jurisdiction, uses Canadian terminology or handles uncertainty appropriately. This project measures these properties separately and retains judge explanations and coverage.

[llm_evals_hpc](https://github.com/viren-ssc/llm_evals_hpc) generates responses on HPC. **LLMEvals prepares and judges responses on an authorized desktop**, using the hosted judge, then creates score tables, workbooks and reports. This project's HPC environment cannot reach the judge gateway. [project2_pdf_extraction](https://github.com/viren-ssc/project2_pdf_extraction) is separate, not a runtime dependency. See the [cross-repository contract](docs/cross_repository_workflow.md). NRC CAN-Bench is [a separate protocol](docs/canbench_import_status.md).

## Evaluation architecture

```mermaid
flowchart LR
    A[CORE questions and metric labels] --> B[llm_evals_hpc: generate answers]
    B --> C[Transfer XLSX or JSONL and provenance]
    C --> D[Desktop: select answer and validate]
    D --> E[Check evidence, frozen plan and permission]
    E --> F[DeepEval fixed steps and rubrics]
    F --> G[Hosted gpt-oss-120b judge]
    G --> H[Per-metric score, reason and checkpoint]
    H --> I[Coverage and metric/language/role summaries]
    I --> J[CSV, JSONL, Excel charts and reports]
    A -. references and context: judge only .-> F
    H -. resume missing or failed tasks .-> F
```

Answers remain unchanged. References/context are judge-side evidence, not automatically part of the tested model's input. A completed judgment is distinct from independent verification of its correctness.

## Seven evaluation metrics

These are the **exact implemented names**. [Full definitions, six fixed steps per metric, exclusions and all 35 scoring bands](docs/metric_definitions.md) reproduce the [source JSON](config/final/2026-11-03-v1/metrics_final.json).

| ID | Final name | Assesses |
|---|---|---|
| M1 | Canadian Context Recognition | Recognizing/applying the Canadian setting and unresolved jurisdiction |
| M2 | Canadian Institutional & Regional Understanding | Institutions, responsibilities and regional differences |
| M3 | Canadian Knowledge Application | Applying Canadian knowledge to the requested scenario |
| M4 | Canadian Language & Terminology | Appropriate Canadian English/French terminology |
| M5 | Canadian Cultural & Societal Understanding | Cultural and societal understanding |
| M6 | Canadian Factual Reliability & Uncertainty | Reliability and appropriate uncertainty |
| M7 | Canadian Factual Knowledge | Correct Canadian factual content |

Each metric uses native bands **0–2, 3–4, 5–6, 7–8, 9–10**, from weak to strong performance according to its exact wording. Scores are normalized once to **0–1**. A score of 0.9 is a rubric rating, not 90% verified factual accuracy. **No overall weighting, composite score or pass/fail policy is approved.** Correctness and completeness are two separately versioned additional metrics, not replacements for M6/M7.

## Methodology and benchmark

Recorded research uses `final-json-factory-v2`, unchanged `2026-11-03-v1` definitions and [v2 interpretation](config/evaluator/scoring_interpretation_v2.txt). GEval receives fixed steps/bands and returns a validated score/reason through the custom HTTPS adapter. M1/M4 use question + answer without reference inputs; the other five metrics require reference answer + context. This is **not uniformly reference-free**.

The judge is `gpt-oss-120b`, with 180-second timeout and bounded HTTP/schema retries. Later runs use four workers within sequential model phases. Temperature/top_p and deployment revision were not fixed or independently attested. English/French use the same definitions; bilingual validity remains uncalibrated. Failed/N/A tasks are not zeros. [Methodology](docs/evaluation_methodology.md) details parsing, retry, aggregation and reproducibility controls.

CORE has **756 unique questions**, **404 EN / 352 FR**, with **756 primary + 1,058 secondary = 1,814 metric assignments/model**. [Benchmark construction evidence](docs/benchmark_methodology.md) explains development, references, required fields, versions and label counts. The [answer-free projection](data/benchmarks/core_756/questions_and_references.jsonl) and [provenance](data/benchmarks/core_756/provenance.json) are included. Earlier approximate counts are superseded; the snapshot does not establish a complete signed question-authoring/review dossier.

## Results and coverage

Latest saved reports: **2026-11-16**, verified for handover **2026-12-07**. Four uploaded model identifiers each have 756 answers, 1,814 Canadian-ness judgments and 1,512 quality judgments: **13,304 successful final judgments; zero final missing/failed tasks**. All are **AI-provisional, pending human calibration**.

| Metric | N/model | GPT-5.6 Luna | Claude Sonnet 5.5 | Gemini-4 Carbon | Grok-4.7 |
|---|---:|---:|---:|---:|---:|
| M1 | 76 | 0.9711 | 0.9474 | 0.9579 | 0.9566 |
| M2 | 234 | 0.7786 | 0.8795 | 0.8808 | 0.7816 |
| M3 | 327 | 0.8037 | 0.8453 | 0.8939 | 0.8107 |
| M4 | 112 | 0.9304 | 0.9143 | 0.9241 | 0.9286 |
| M5 | 174 | 0.7534 | 0.8305 | 0.8287 | 0.7759 |
| M6 | 253 | 0.7628 | 0.7253 | 0.6949 | 0.7731 |
| M7 | 638 | 0.8367 | 0.8566 | 0.8766 | 0.8409 |
| Correctness | 756 | 0.9044 | 0.8791 | 0.8876 | 0.9167 |
| Completeness | 756 | 0.8528 | 0.8962 | 0.9275 | 0.8567 |

[Latest results](docs/latest_results.md) link to English/French tables, retries, exact configurations, all explanations and existing Excel charts. [Earlier experiments](results/README.md) retain 20,862 judgments across original, mixed-temperature, cleaned and quality conditions. These conditions must not be pooled as independent questions or silently treated as one comparable ranking.

Model labels are not independently certified revisions. Generation settings are missing; historical context was restored for 168 questions/model, retaining the upload. Completion does not establish reference truth, judge reliability or scientific validity. No new evaluations were launched for delivery.

## Quick start — PowerShell

Python **3.13** matches the recorded environment; package metadata permits 3.11+. Start from the repository root:

```powershell
git clone https://github.com/viren-ssc/LLMEvals.git
Set-Location LLMEvals
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
.\.venv\Scripts\python.exe -m pip install --no-deps -e .
```

Offline checks require no credentials or inference:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -m "not integration" --basetemp .tmp\offline-tests
.\.venv\Scripts\python.exe -m canadianness_eval.cli validate-dataset --input data\examples\handover_synthetic.jsonl
.\.venv\Scripts\python.exe scripts\audit_handover.py --output .tmp\handover-audit.json
.\.venv\Scripts\python.exe scripts\verify_three_model_report.py
```

The synthetic file demonstrates validation, not a meaningful judge score. [The complete run guide](docs/run_answered_benchmark.md) supplies commands to prepare a selected answer column, validate, run a small pilot, run a full authorized evaluation, resume, aggregate and export tables/workbooks. Generic CLI scoring requires a genuinely human-approved frozen YAML; **none is bundled as approved**, and that pathway differs from historical research v2. Do not fabricate approval to run the example.

Configure an authorized live judge later:

```powershell
if (!(Test-Path .env)) { Copy-Item .env.example .env }
notepad .env
```

Set approved `LLM_KEY`, `LLM_MODEL=gpt-oss-120b`, and retain recorded gateway/timeout. The desktop needs network access and data-sharing/run authorization. Never commit credentials. `check-connection`, pilots and scoring commands make live requests. No HPC resource is needed for judging.

Historical resume requires the original raw/checkpoint/protected-pilot bundle at its recorded paths, obtained from the project custodian. Git reporting exports are not that bundle. [Report reproduction](docs/latest_results.md#reproduce-reporting-without-judging) explains aggregation and chart generation from saved scores in a disposable copy; [optional dependencies](requirements-reporting.txt) cover reporting imports. Outputs are indexed under `results/` and `outputs/`.

## Input and output contract

Generic UTF-8 JSONL accepts one selected answer per record:

```json
{"question_id":"SYNTH-001","question":"Say hello.","model_answer":"Hello.","reference_answer":null,"reference_context":[],"source_urls":[],"reference_ids":[],"applicable_metrics":["M1"],"model_variant":"synthetic_demo","provenance":"Synthetic schema example only","illustrative":true}
```

This demonstrates schema, not Canadian-ness content. [Input schema](docs/dataset_format.md) specifies fields/evidence; [output fields](docs/input_output.md) distinguish generic and research records. Add a new model using a selected response column and new model/run identifier, retaining source provenance. Do not change the judge methodology or reuse an old output path.

Research outputs retain question/model/language, metric/role, score, judge reason, evidence flags where supported, status/error, attempts, timestamps and configuration hashes. Generic outputs have their own schema and lowercase statuses. Aggregates retain denominators/failures; manifests bind run settings. Runtime request logs remain ignored.

## Repository map

```text
LLMEvals/
├── src/canadianness_eval/   Gateway, schemas, scoring, checkpoints and exporters
├── config/final/           Exact seven-metric JSON, steps and rubrics
├── config/evaluator/       Fixed interpretation and evaluator settings
├── config/research/        Recorded plans and execution permissions
├── data/benchmarks/        CORE questions/references and provenance
├── data/incoming/          Untouched supplied answered datasets
├── data/processed/         Selected-model inputs and validation
├── results/               Five human-facing experiment indexes
├── outputs/               Allowlisted final exports; runtime files ignored
├── scripts/               Preparation, reporting and offline audits
├── tests/                 Offline suite; live test requires opt-in
└── docs/                  Methodology, execution, handover and labelled history
```

Root compatibility artifacts remain because manifests/code reference their paths. [Organization record](docs/repository_organization/README.md) explains the earlier layout; [handover](docs/handover/README.md) identifies later additions and excluded malformed CAN-Bench imports.

## Documentation index

| Need | Guide |
|---|---|
| Installation/configuration, pilot/full run, resume and export | [Execution guide](docs/run_answered_benchmark.md) |
| Recorded judging and aggregation | [Evaluation methodology](docs/evaluation_methodology.md) |
| Seven definitions, fixed steps and exact rubrics | [Metric definitions](docs/metric_definitions.md) |
| Judge prompts | [Factory source](src/canadianness_eval/calibration/factory.py), [v2 interpretation](config/evaluator/scoring_interpretation_v2.txt) |
| Architecture/development | [Architecture](docs/architecture.md), [implementation evidence](docs/implementation_run_report.md) |
| Benchmark construction, versions and new questions | [Benchmark methodology](docs/benchmark_methodology.md) |
| Formats and adding a model | [Input schema](docs/dataset_format.md), [output contract](docs/input_output.md), [execution guide](docs/run_answered_benchmark.md) |
| HPC interface | [Cross-repository workflow](docs/cross_repository_workflow.md) |
| Results/reports and bilingual tables | [Latest results](docs/latest_results.md), [historical results](results/README.md) |
| Calibration/limitations/future research | [Human protocol](docs/human_calibration_protocol.md), [research limits](docs/research_methodology.md) |
| Reproduction, maintenance, versioning and missing final report | [Handover](docs/handover/README.md) |
| Tests, security and delivery checks | [Verification](docs/handover/verification.md), [audit](docs/handover/audit.json) |
| Troubleshooting/Git | [Troubleshooting](docs/troubleshooting.md), [Git and secrets](docs/git_and_secrets.md) |
| Separate NRC CAN-Bench import | [Integrity/scope status](docs/canbench_import_status.md) |

## Status and handover

Latest recorded scoring is complete; calibration and scientific validation remain outstanding. Preserve exact benchmark/evidence, response strings, applicability, rubric/prompt/configuration hashes and aggregation policies. Version future changes rather than editing historical methodology. The user confirmed public distribution approval for this remote on 2026-12-07. [Handover](docs/handover/README.md) identifies maintenance and reproduction gaps.
