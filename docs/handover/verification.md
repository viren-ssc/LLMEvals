# Delivery verification — 2026-12-07

- Offline unit suite: **134 passed, one live integration test deselected**. Initial sandbox runs failed on temporary-directory access; the unchanged suite passed with host filesystem access and workspace-local basetemp. No live test or judge request was executed.
- [Saved-result audit](audit.json): 756 unique questions, 404 EN/352 FR, 1,814 CORE assignments/model; eight later model/phase exports contain 13,304 unique successful final judgments with bounded scores, explanations and exact uploaded answer strings.
- Both November 16 report manifests' output and source hashes verified. This is saved-artifact verification, not a live reproduction of judging.
- Starting-HEAD history screening checked **392 reachable blobs**, including text members of Office/ZIP archives, against recognizable token/private-key patterns and known local secret values. No suspected secrets or blobs over 50 MiB were found. Pattern screening cannot certify absence of all confidential content.
- The user confirmed public distribution approval. Gateway identifiers and historical personal paths remain part of recorded configuration/provenance; no credentials are included. Local `.env`, environments, raw requests and incomplete CAN-Bench packages remain excluded. No history was rewritten.

Current-file secret screening checked 589 Git-visible files with no suspected secrets. All 17,301 protected historical files matched their recorded hashes. Navigation validation covers 181 current documentation/result links, including heading fragments, with no broken or unpublished targets. It parses 110 Python files and imports seven core modules without contacting a judge. Seventeen older links to excluded pilot/calibration artifacts are now explicit runtime-bundle references rather than unavailable downloads.

The immutable-byte `.gitattributes` setting is retained. Git's default whitespace check treats preserved CRLF as whitespace; checking authored documentation/code with `core.whitespace=cr-at-eol` passes. No historical line endings were normalized.

The export allowlist contains 127 files (240.8 MiB before Git compression). Canonical per-run scores and original report/workbook representations overlap intentionally: the reports' original manifests bind those files by hash. Retaining those dependencies permits independent verification without modifying published report manifests. Raw runtime requests and extra per-role/format copies are not newly included beyond those dependencies.

Remote verification and independent-clone outcomes are in the [published delivery record](delivery.md). See [handover](README.md) for limits. No inference, HPC job or paid API request was made.

The independent clean clone exposed one historical-workload test that relied on a local credential and protected pilot bundle. That test now uses a synthetic credential locally and explicitly skips when the undistributed runtime bundle is absent. Its approval-gate assertions are unchanged; synthetic approval/retry tests still execute. Full-runtime and clean-clone test counts are reported separately in the delivery record.
