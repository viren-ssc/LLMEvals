"""Validate and separate the supplied long-form answers without judge calls."""
import hashlib
import json
from collections import Counter, defaultdict

from canadianness_eval.calibration.schema import load_cases
from canadianness_eval.final_metrics import file_hash
from canadianness_eval.settings import ROOT


def main():
    source = ROOT / "canadianness_756_four_models_judge_ready.jsonl"
    destination = ROOT / "data/processed/four_model_upload_20261113_v2"
    baseline = {c.question_id: c for c in load_cases(ROOT / "data/processed/llama_756_v1/all_cases.jsonl")}
    groups = defaultdict(list)
    issues = []
    context_differences = []
    keys = Counter()
    rows = [json.loads(line) for line in source.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
    for r in rows:
        model, qid = r["model_id"], r["question_id"]
        groups[model].append(r)
        keys[model, qid] += 1
        if qid not in baseline:
            issues.append([model, qid, "unknown_question"])
            continue
        case = baseline[qid]
        for name in ("question", "reference_answer", "language", "primary_metric"):
            if r.get(name) != getattr(case, name):
                issues.append([model, qid, name])
        context = r.get("reference_context")
        if isinstance(context, str):
            context = [context]
        if context != case.reference_context:
            context_differences.append(dict(model=model, question_id=qid,
                                            uploaded_context=context,
                                            judging_context=case.reference_context))
        if set(r["applicable_metrics"]) != set(case.applicable_metrics) or len(r["applicable_metrics"]) != len(case.applicable_metrics):
            issues.append([model, qid, "applicable_metrics"])
        answer = r.get("model_response")
        if not isinstance(answer, str) or not answer.strip():
            issues.append([model, qid, "empty_answer"])
            continue
        if r.get("model_response_sha256") != hashlib.sha256(answer.encode("utf-8")).hexdigest():
            issues.append([model, qid, "answer_hash"])
        for field, expected in (("input", r["question"]), ("actual_output", answer), ("expected_output", r["reference_answer"]), ("context", context)):
            if field in r and r[field] != expected:
                issues.append([model, qid, field])
    if len(groups) != 4:
        issues.append(["expected_four_models", len(groups)])
    for model, records in groups.items():
        if len(records) != 756 or {r["question_id"] for r in records} != set(baseline):
            issues.append([model, "coverage"])
    issues.extend([[m, q, "duplicate"] for (m, q), count in keys.items() if count != 1])
    destination.mkdir(parents=True, exist_ok=True)
    metadata_fields = sorted(set().union(*(set(r) for r in rows)))
    report = dict(source=str(source.relative_to(ROOT)), source_sha256=file_hash(source),
                  rows=len(rows), models={m: len(v) for m, v in groups.items()},
                  issues=issues, status="VALID" if not issues else "BLOCKED",
                  context_differences=context_differences,
                  context_policy="Use exact historical CORE context per user's constant-conditions instruction; uploaded contexts retained in source_records.jsonl and this report. Answers unchanged.",
                  supplied_fields=metadata_fields,
                  generation_settings_present={k: sum(k in r for r in rows) for k in ["system_prompt", "temperature", "top_p", "max_tokens", "finish_reason", "model_revision"]},
                  split_files={})
    if not issues:
        for index, (model, records) in enumerate(groups.items(), 1):
            folder = destination / f"model_{index}"
            folder.mkdir(exist_ok=True)
            cases, generations = [], []
            for r in records:
                case = baseline[r["question_id"]].model_dump()
                case.update(model_variant=model, model_answer=r["model_response"],
                            dataset_version="four-model-" + report["source_sha256"][:12],
                            provenance="User-supplied four-model JSONL; exact answers unchanged; original source retained")
                cases.append(case)
                generations.append(dict(question_id=r["question_id"], evaluated_model=model, answer=r["model_response"], status="success"))
            for name, contents in (("source_records.jsonl", records), ("all_cases.jsonl", cases), ("generations.jsonl", generations)):
                path = folder / name
                payload = "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in contents)
                if path.exists() and path.read_text(encoding="utf-8") != payload:
                    raise ValueError("Existing separated data differs: " + str(path))
                if not path.exists():
                    path.write_text(payload, encoding="utf-8", newline="\n")
            load_cases(folder / "all_cases.jsonl")
            report["split_files"][model] = dict(path=str(folder.relative_to(ROOT)), cases_sha256=file_hash(folder / "all_cases.jsonl"))
    path = destination / "validation_manifest.json"
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(dict(status=report["status"], rows=len(rows), models=report["models"],
                          issues=issues, context_differences=len(context_differences),
                          affected_questions=len({r['question_id'] for r in context_differences}),
                          generation_settings_present=report["generation_settings_present"],
                          split_files=report["split_files"]), ensure_ascii=False))


if __name__ == "__main__":
    main()
