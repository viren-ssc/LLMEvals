# Troubleshooting

| Symptom | Action |
|---|---|
| pytest temporary-directory permission error | Use `--basetemp .tmp/offline-tests`; managed Windows environments may also require host filesystem permission. Keep integration tests excluded. |
| Import/dependency error | Install requirements-lock.txt and the editable package with --no-deps in a dedicated environment. Optional reference verification has its own lock. |
| Missing LLM_KEY or 401/403 | Configure the approved desktop credential/network access. Do not substitute another judge. Keep credentials out of Git. |
| 429, timeout, transient 5xx | Bounded retries are built in. Preserve checkpoints and resume unchanged after recovery. |
| Hash mismatch | Investigate source/configuration/software drift; do not rewrite manifests/approvals to pass a gate. |
| Missing protected-pilot/raw/checkpoint files after cloning | Obtain the original runtime bundle. Reporting exports cannot resume historical runs. |
| No approved frozen YAML | Generic scoring requires genuine human approval; provisional research permission is a separate protocol. |
| Missing response/evidence | Repair preparation in a new input version; do not invent answers, references or scores. |
| Task count differs from question count | Multiple metrics can apply to one question; report both counts. |
| CAN-Bench filename will not parse | See [import integrity status](canbench_import_status.md); recover the canonical package. |
| Missing final initiative report | Detailed evaluation reports are available; obtain the final dossier's institutional location from the owner. |

Inspect status/error, attempts and missing/failure exports before resuming. A successful process exit does not prove coverage. Never replace missing scores with zero.
