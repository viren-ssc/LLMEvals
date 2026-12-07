# Final handover — 2026-12-07

See the [published delivery and independent-clone record](delivery.md) for commit references, exact checks and remaining limitations.

## Starting state and distribution

Local repository: `C:\Users\BhanderV\Desktop\LLMEvals`. Branch `main`; HEAD and fetched `origin/main` both `6543db02616467101fbcb534fcaf4f6497ac13b1`; no unpublished local commits and no tracked working-tree/index modifications at the start. New four-model code/data and unrelated loose CAN-Bench imports were untracked. Starting refs/status and working/index patches were retained in ignored `.tmp/handover/`; all original untracked files were preserved. Source files were inspected before changes; no repository AGENTS.md was found.

The user explicitly confirmed the existing public `viren-ssc/LLMEvals` remote is approved for project benchmarks, responses, results and reports. GitHub metadata reports default branch `main`, owner account type User, visibility public; the connected GitHub app itself has read-only permission. Git transport access is checked separately. No visibility change, force push, shared-history rewrite or release tag is authorized by inference.

## What is canonical

Use [methodology](../evaluation_methodology.md), [exact metrics](../metric_definitions.md), [benchmark record](../benchmark_methodology.md) and [latest results](../latest_results.md). Fixed-JSON v2 CORE judging and separately versioned correctness/completeness are the implemented recorded research workflows. Pilot/readiness notes and `docs/history/` preserve development stages. The original four experiments remain under `results/01_*` through `04_*`; the later four-model supplied-answer experiment has its own result index.

No frozen scorer, prompt, band, threshold, metric weight, answer or benchmark was edited or relocated. Historical paths remain because manifests hash code, paths, inputs and protected pilot files. Organization uses indexes and explicit export allowlists. Runtime raw requests, checkpoints, environments, credentials, extra reporting copies and malformed CAN-Bench imports are excluded from new publication. The unreferenced 46.5 MB expanded `canadianness_756_four_models_metric_tasks.jsonl` stays local and ignored; canonical supplied answers and frozen task plans are included. Existing tracked historical files are preserved.

## Reproduce and maintain

1. Install the locked environment and editable package using the README. Use the synthetic offline fixture and tests before configuring credentials.
2. Verify saved exports with `scripts/audit_handover.py`; inspect [audit results](audit.json). This proves selected record/hash/count invariants, not a fresh judge reproduction.
3. To resume an old run, obtain the complete original raw/checkpoint/protected-pilot bundle from the project custodian and preserve its relative paths. Git reporting exports alone are not a resume bundle. This handover cannot supply an undocumented institutional storage location or named custodian.
4. Keep the same source responses, evidence, labels, rubrics, template, judge, packages and plan. Follow [execution guide](../run_answered_benchmark.md). Commands that contact the judge require network access and actual run/data-sharing authorization. None were executed during handover.
5. For a new model, preserve original responses and generation provenance, choose a new model/run ID and validated input version, then obtain genuine authorization. Do not replace an old model's files or forge approvals. Generic approved-YAML scoring is a different protocol; do not present its outputs as the historical v2 protocol.
6. For metric/prompt/judge/benchmark changes, create a new version, document rationale and comparability impacts, retain old definitions and recalibrate before scientific claims. Never update old manifests to mask drift.

## Outstanding research and operational limits

All saved latest CORE tasks are complete, but results remain **AI-provisional, pending human calibration**. Human bilingual calibration, repeat-judge reliability, reference review, prompt-injection robustness, provider revision provenance and controlled generation conditions remain incomplete. No overall weighting is approved. Archived source filenames can contain personal paths as provenance; configuration/runtime access must be set up for a new desktop.

The broader final co-op/initiative report and comprehensive approved benchmark-authoring dossier were not identifiable in the inspected repository or Desktop report-name search. Available detailed evaluation reports are linked prominently; they are not relabelled as the final initiative report. Three external temperature-0 per-model PDFs exist under Desktop/reports, but are not a comprehensive project report and were not copied as duplicate historical reporting. Obtain the final institutional document and its access location from the project owner before adding a canonical link.

Loose NRC CAN-Bench imports are malformed/incomplete and remain local; see [import status](../canbench_import_status.md). Do not claim CAN-Bench reproduction or completion. Optional reference verification has separate dependencies (`requirements-verification-lock.txt`) and is not the answer scorer.

See [delivery verification](verification.md) for actual offline results, security screening and publication checks. No expensive evaluation, paid inference, HPC job or companion-repository modification is part of this delivery.
