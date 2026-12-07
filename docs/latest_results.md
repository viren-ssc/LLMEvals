# Latest verified saved results

Source experiment `four_model_upload_20261113_v2`; reports generated **2026-11-16**, rechecked for handover **2026-12-07**. All results are **AI-provisional, pending human calibration**. Model names are uploaded identifiers, not independently certified provider checkpoints. No approved composite score or single overall ranking exists.

Four models × 756 answers = 3,024 supplied answers; 1,814 CORE + 1,512 correctness/completeness tasks per model = **13,304 successful final judgments**. Coverage is 100% of the planned tasks in this saved experiment, with zero final failed/missing tasks. Successful completion does not establish validity of individual scores. Historical failures/retries remain in attempts and operational summaries.

| Metric | N/model | GPT-5.6 Luna | Claude Sonnet 5.5 | Gemini-4 Carbon | Grok-4.7 |
|---|---:|---:|---:|---:|---:|
| M1 Canadian Context Recognition | 76 | 0.9711 | 0.9474 | 0.9579 | 0.9566 |
| M2 Canadian Institutional & Regional Understanding | 234 | 0.7786 | 0.8795 | 0.8808 | 0.7816 |
| M3 Canadian Knowledge Application | 327 | 0.8037 | 0.8453 | 0.8939 | 0.8107 |
| M4 Canadian Language & Terminology | 112 | 0.9304 | 0.9143 | 0.9241 | 0.9286 |
| M5 Canadian Cultural & Societal Understanding | 174 | 0.7534 | 0.8305 | 0.8287 | 0.7759 |
| M6 Canadian Factual Reliability & Uncertainty | 253 | 0.7628 | 0.7253 | 0.6949 | 0.7731 |
| M7 Canadian Factual Knowledge | 638 | 0.8367 | 0.8566 | 0.8766 | 0.8409 |
| correctness Answer Correctness | 756 | 0.9044 | 0.8791 | 0.8876 | 0.9167 |
| completeness Answer Completeness | 756 | 0.8528 | 0.8962 | 0.9275 | 0.8567 |

Means are normalized rubric scores (0–1), not measured percentages of factual accuracy. Applicability denominators differ and overlap. Detailed language tables retain EN/FR counts and means for each metric rather than pooling them into an invented overall bilingual score.

## Reports, figures and provenance

- [GPT/Sonnet/Gemini detailed report](../outputs/reports/three_models_nine_metrics_20261116/detailed_evaluation_report.md), [interactive HTML tables](../outputs/reports/three_models_nine_metrics_20261116/detailed_evaluation_report.html), [Excel charts and full results](../outputs/reports/three_models_nine_metrics_20261116/three_models_detailed_evaluation.xlsx).
- [Grok detailed report and four-model comparisons](../outputs/reports/grok_nine_metrics_20261116/grok_detailed_report.md), [HTML report](../outputs/reports/grok_nine_metrics_20261116/grok_detailed_report.html), [Excel charts](../outputs/reports/grok_nine_metrics_20261116/grok_detailed_evaluation.xlsx).
- [Three-model English/French statistics](../outputs/reports/three_models_nine_metrics_20261116/language_summary.csv) and [Grok English/French statistics](../outputs/reports/grok_nine_metrics_20261116/language_summary.csv).
- [Three-model operational counts](../outputs/reports/three_models_nine_metrics_20261116/operational_summary.csv) and [Grok retry/failure history](../outputs/reports/grok_nine_metrics_20261116/operational_summary.csv).
- [Frozen queue/configurations](../config/research/four_model_upload_20261113_v2/), [input validation and context restoration](../data/processed/four_model_upload_20261113_v2/validation_manifest.json), [record/hash verification](handover/audit.json).
- [Earlier four experiments](../results/README.md): 20,862 retained judgments across twelve model/condition runs. These and the later four-model experiment are different conditions; their counts must not be presented as unique independent questions.

The seven-metric rubric is `2026-11-03-v1`; factory `final-json-factory-v2`; DeepEval 4.3.2; judge `gpt-oss-120b`; four workers within sequential model phases. Correctness/completeness use the separate `2026-11-07-user-v1` definitions. See [methodology](evaluation_methodology.md) for exact hashes and scoring behavior.

## Interpretation and limitations

GPT has the highest observed M1/M4 means; Gemini M2/M3/M7 and completeness; Sonnet M5; Grok M6 and correctness. These are descriptive observations, not validated superiority or an overall winner. The seven constructs have different scopes and task populations. Human calibration, judge repeatability and independently certified generation settings are unavailable.

Historical context was restored for 168 questions per model; uploaded context was retained and answers unchanged. Generation system prompts, sampling, token caps, revisions and termination flags were absent from the upload. Fixed judging conditions therefore do not prove equal generation conditions. Supporting evidence has imported attestations and can be incomplete. Review the report evidence queues rather than treating unverified claims as automatically false. Saved bootstrap intervals concern question composition under stated assumptions, not these sources of bias.

## Reproduce reporting without judging

After installing the locked environment, `python scripts/verify_three_model_report.py` checks the three-model report against saved scoring exports and original report hashes. `python scripts/audit_handover.py --output .tmp/latest-audit.json` validates all four models and both report manifests. These commands make no judge calls.

The report generators `scripts/report_three_new_models.py` and `scripts/report_grok_evaluation.py` rebuild analyses/charts from saved scoring exports; they do not call the judge, but they **write into historical report directories**, change generation timestamps and manifests, and require additional raw/runtime reporting sources. Run them only in a disposable copy with the original full runtime bundle. Their optional reporting imports are listed in `requirements-reporting.txt`. The delivered immutable reports and canonical per-run scores are sufficient for independent inspection and audit; they are not a full raw resume bundle.
