# Published delivery record — 2026-12-07

Repository: [viren-ssc/LLMEvals](https://github.com/viren-ssc/LLMEvals), **public**, user-approved distribution; canonical branch `main`.

Starting local/fetched remote commit: `6543db02616467101fbcb534fcaf4f6497ac13b1`.

| Commit | Delivery |
|---|---|
| `220de0a` | Documentation, exact method/rubric navigation, unchanged four-model implementation, approved saved results/reports |
| `f3a1f95` | Include immutable 187-byte report dependency and verify all report dependencies are tracked |
| `5c2b50d` | Isolate the historical-runtime test from real credentials and explicitly skip it without its excluded bundle |

An independent **shallow clone from GitHub**, updated through `5c2b50d`, was checked with the existing locked Python environment and its own `src/` on PYTHONPATH. It did not use the original repository's package source or `.env`.

- **133 tests passed, one historical-runtime test skipped, one live integration test deselected.** The full local bundle previously passed all 134 offline tests; the isolated historical test also passed after its synthetic-credential fix.
- The clone audit verified all **13,304** latest successful judgments, exact source answer strings, bounds, uniqueness and both report manifests' source/output hashes.
- Navigation: **181 checked links**, no missing paths/anchors or unpublished report dependencies; 110 Python files parsed and seven core modules imported.
- The three-model report independently passed 27 summary comparisons, source/output hashes and workbook/table checks.
- All **17,301 protected historical artifacts** were unchanged locally; no changed delivery path intersects that protected manifest. Frozen source/scoring/benchmark/rubric bytes were preserved.
- Git-visible files and starting reachable history were screened for known-local secrets and recognizable token/private-key patterns, including Office/archive text members. No suspected secrets were found. This is bounded screening, not certification of all possible confidential content.
- `pip check` found no broken requirements in the shared locked environment. A fresh dependency download/install was not attempted.
- GitHub's rendered README HTML was inspected for the new heading, latest judgment table, methodology links and Mermaid block. Browser interaction/rendering of the Mermaid diagram itself was not separately tested.

The initial push and a full-history clone encountered transport resets. HTTP/1.1 push succeeded, and the shallow remote clone verified the delivered final tree. The broad final initiative report is still unidentified; detailed evaluation reports are published. Malformed CAN-Bench imports and the unreferenced expanded task-table duplicate remain preserved locally and ignored. Raw/checkpoint/protected-pilot artifacts require separate authorized transfer for historical resume.

This final record is added in a documentation-only follow-up commit; the offline-tested implementation is the commit above. No evaluation, paid inference, HPC job, tag creation, visibility change, force push, history rewrite or companion-repository modification occurred. Normal pushes to `main` were accepted; no pull request was required by the remote.
