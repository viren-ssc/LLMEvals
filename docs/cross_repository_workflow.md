# Cross-repository interface

| Repository | Responsibility | Output |
|---|---|---|
| [llm_evals_hpc](https://github.com/viren-ssc/llm_evals_hpc) | Slurm/GPU response generation and generation provenance | Answered XLSX/wide JSONL, raw responses and integrity/configuration records |
| [LLMEvals](https://github.com/viren-ssc/LLMEvals) | Desktop response preparation, judge calls, per-metric scoring, aggregation and reports | Checkpoints, scores/reasons, summaries and workbooks |
| [project2_pdf_extraction](https://github.com/viren-ssc/project2_pdf_extraction) | Separate PDF-extraction project | Not a required runtime dependency of CORE judging |

The actual remote name is **LLMEvals**, although the handover request called it LLM_evals. The HPC README and `docs/icelab_handoff.md` identify the original benchmark, answer-column mapping and transfer contract. The HPC source module `src/llm_evals/export.py` exports original benchmark columns plus selected model-answer columns. `scripts/prepare_judge_dataset.py` validates and packages an already answered dataset while preserving provenance. Neither its scores nor inference commands should be substituted for this repository's judge protocol.

Only the question enters the HPC tested-model inference path; references/context are retained for judging. Transfer completed answered exports, original benchmark, raw generation metadata, configurations and integrity reports through the approved organizational mechanism. This repository's `scripts/prepare_answered_dataset.py` selects `llama_answer`, `gc_llm_answer`, `apertus_answer` or another explicitly chosen answer column and outputs the [generic schema](dataset_format.md). Keep source metadata separately because conversion deliberately excludes other model answers and does not copy every generation field.

Judging occurs on an authorized desktop that can reach the configured gateway; this project's HPC environment cannot reach it. The hosted judge performs inference remotely; the desktop orchestrates requests and writes results. Do not move credentials into an HPC export or clone. Preserve generation finish/truncation flags, model revision and sampling metadata when available; a nonempty saved response can still be token-capped.

`research_exports.py` and the reporting scripts in this repository produce evaluation tables, Excel charts and reports. HPC diagnostics describe generation, not Canadian-ness performance. No source code or large datasets were copied from a companion repository for this handover, and no companion repository was modified. Remote URLs and the HPC README were checked on 2026-12-07; remote link availability does not establish matching generation provenance for every supplied answer label.
