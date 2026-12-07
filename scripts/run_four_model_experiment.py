"""New-data adapter and supervisor around the two unchanged historical scorers."""
import argparse
import ctypes
import json
import subprocess
import sys
import time
from pathlib import Path

from canadianness_eval import general_quality_run as quality
from canadianness_eval.calibration.schema import load_cases
from canadianness_eval.final_metrics import file_hash
from canadianness_eval.hpc_workflow import save_jsonl
from canadianness_eval.research_run import authorize, confirmation, exclusive, prepare as prepare_core
from canadianness_eval.settings import ROOT
from canadianness_eval.storage import now, versions, write_json
from canadianness_eval.verification.db import process_lock

ID = "four_model_upload_20261113_v2"
CONFIG = ROOT / "config/research" / ID
DATA = ROOT / "data/processed" / ID
STATE = ROOT / "outputs/queues" / ID
SOURCE = ROOT / "canadianness_756_four_models_judge_ready.jsonl"
INSTRUCTION = "Lets move on if there is nothing needed. Also make sure the scoring happens at the highest concurrency so that we can finish this faster. Lets move!"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def rel(path):
    return path.relative_to(ROOT).as_posix()


def freeze(path, value):
    if path.exists():
        if read(path) != value:
            raise ValueError("Frozen artifact differs: " + str(path))
    else:
        exclusive(path, value)


def models():
    return read(DATA / "validation_manifest.json")["split_files"]


def core_id(model):
    return model + "_core_20261113_v2"


def quality_id(model):
    return model + "_quality_20261113_v2"


def prepare():
    validation = read(DATA / "validation_manifest.json")
    if validation["status"] != "VALID" or validation["source_sha256"] != file_hash(SOURCE):
        raise ValueError("Upload validation/hash mismatch")
    preflight = read(CONFIG / "preflight.json")
    for path, expected in preflight["locked_files_sha256"].items():
        if file_hash(ROOT / path) != expected:
            raise ValueError("Preflight protocol changed: " + path)
    STATE.mkdir(parents=True, exist_ok=True)
    software = {rel(Path(__file__).resolve()): file_hash(__file__)}
    queue = dict(queue_id=ID, models=list(models()), concurrency=4,
                 selection="Fastest tested: 36.82 successes/min at 4 workers vs 33.45 at 8 and 30.83 at 16; global maximum not established",
                 source_sha256=file_hash(SOURCE), total_tasks=13304,
                 tasks_per_model=3326, sequential_model_runs=True,
                 context_policy=validation["context_policy"], software_sha256=software,
                 verbatim_execution_instruction=INSTRUCTION)
    freeze(CONFIG / "queue.json", queue)
    for model, info in models().items():
        folder = ROOT / info["path"]
        plan_path = CONFIG / core_id(model) / "experiment.json"
        approval = plan_path.parent / "execution_approval.json"
        if not plan_path.exists():
            draft = prepare_core(folder / "draft/experiment.json", run_id=core_id(model),
                                 model=model, cases_path=folder / "all_cases.jsonl",
                                 generations_path=folder / "generations.jsonl")
            draft.update(execution_engine="concurrent-research-v1",
                         policy_basis="User authorized four new model runs with the unchanged historical nine-metric protocol",
                         response_variant="as_supplied",
                         missing_generation_metadata="System prompts, sampling settings, limits, revisions and termination flags absent from upload; not inferred.")
            draft["judge"]["concurrency"] = 4
            draft["software_sha256"].update(software)
            draft["software_sha256"]["src/canadianness_eval/concurrent_research.py"] = file_hash(ROOT / "src/canadianness_eval/concurrent_research.py")
            for p in (SOURCE, CONFIG / "queue.json", DATA / "validation_manifest.json"):
                draft["input_sha256"][rel(p)] = file_hash(p)
            exclusive(plan_path, draft)
            exclusive(plan_path.parent / "authorization_source.json", dict(verbatim_instruction=INSTRUCTION,
                       prior_scope="Four uploaded models, all seven Canadian-ness plus correctness and completeness metrics",
                       experiment_sha256=file_hash(plan_path), execution_permission_only=True))
        if not approval.exists():
            authorize(plan_path, approval, approved_by="User instruction in this conversation; see authorization_source.json",
                      statement=confirmation(read(plan_path)))
        quality_cases = []
        for c in load_cases(folder / "all_cases.jsonl"):
            quality_cases.append(dict(question_id=c.question_id, evaluated_model=model,
                model_answer=c.model_answer, question=c.question, reference_answer=c.reference_answer,
                reference_context=c.reference_context, language=c.language,
                original_primary_metric=c.primary_metric, original_secondary_metrics=c.secondary_metrics,
                response_variant="as_supplied", evidence_provenance="Exact historical CORE benchmark evidence; imported attestation, not new independent verification"))
        quality_dir = DATA / "quality" / model
        quality_dir.mkdir(parents=True, exist_ok=True)
        quality_path = quality_dir / "cases.jsonl"
        if not quality_path.exists():
            save_jsonl(quality_path, quality_cases)
        elif [json.loads(line) for line in quality_path.read_text(encoding="utf-8").splitlines()] != quality_cases:
            raise ValueError("Quality cases differ")
    # Preserve all historical metric/prompt/checkpoint implementations.
    plan = read(quality.PLAN)
    for k in ("input_sha256", "software_sha256"):
        plan[k] = dict(plan[k])
    plan.update(experiment_id=ID + "_quality", models=list(models()),
                run_ids={m: quality_id(m) for m in models()}, total_tasks=6048,
                parent_completion=None, tasks_path=None, response_variant="as_supplied",
                adapter="Historical general_quality_run functions, configured to isolated new paths; checkpoint response provenance relabelled as_supplied only")
    plan["input_sha256"] = {rel(p): file_hash(p) for p in [
        SOURCE, CONFIG / "queue.json", quality.SOURCE, quality.CONFIG / "metrics_extracted.json",
        *[DATA / "quality" / m / "cases.jsonl" for m in models()]]}
    plan["software_sha256"].update(software)
    freeze(CONFIG / "quality_experiment.json", plan)
    auth_path = CONFIG / "quality_execution_approval.json"
    if not auth_path.exists():
        exclusive(auth_path, dict(status="EXECUTION_AUTHORIZED", execution_authorized=True,
            authorized_at=now(), authorized_by="User instruction in this conversation",
            experiment_sha256=file_hash(CONFIG / "quality_experiment.json"), verbatim_instruction=INSTRUCTION,
            scientific_validity_approved=False, team_approval=False, rubric_empirically_calibrated=False))
    print(json.dumps(dict(state="PREPARED", models=list(models()), tasks=13304, concurrency=4)), flush=True)


def configure_quality():
    quality.CONFIG = CONFIG
    quality.PLAN = CONFIG / "quality_experiment.json"
    quality.APPROVAL = CONFIG / "quality_execution_approval.json"
    quality.PROCESSED = DATA / "quality"
    quality.STATE = STATE / "quality"
    quality.MODELS = list(models())
    quality.run_id = quality_id
    original_publish = quality.publish

    def publish(path, value):
        # This field is provenance only and is never included in the judge prompt.
        if isinstance(value, dict) and "response_variant" in value:
            value["response_variant"] = "as_supplied"
        return original_publish(path, value)

    quality.publish = publish


def counts(model, phase):
    from canadianness_eval.calibration.evaluate import read_results
    name = core_id(model) if phase == "core" else quality_id(model)
    rows = [r for r in read_results(ROOT / "outputs/evaluations" / name) if r["applicable"]]
    planned = 1814 if phase == "core" else 1512
    good = sum(r["status"] == "SUCCESS" for r in rows)
    return dict(successful=good, failed=sum(r["status"] != "SUCCESS" for r in rows), pending=planned-len(rows), planned=planned)


def event(kind, **kwargs):
    value = dict(timestamp=now(), event=kind, **kwargs)
    STATE.mkdir(parents=True, exist_ok=True)
    with (STATE / "supervision.jsonl").open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(value) + "\n")
    print(json.dumps(value), flush=True)


def supervise():
    with process_lock(STATE / "supervisor.lock"):
        if sys.platform == "win32":
            ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)
        try:
            for model in models():
                for phase in ("core", "quality"):
                    stalled = 0
                    while counts(model, phase)["successful"] < counts(model, phase)["planned"]:
                        before = counts(model, phase)["successful"]
                        event("RUN_START", model=model, phase=phase, counts=counts(model, phase))
                        log = STATE / f"{model}_{phase}.log"
                        with log.open("a", encoding="utf-8") as handle:
                            child = subprocess.Popen([sys.executable, "-u", str(Path(__file__).resolve()), phase, "--model", model],
                                                     cwd=ROOT, stdout=handle, stderr=subprocess.STDOUT)
                            while child.poll() is None:
                                time.sleep(60)
                                event("PROGRESS", model=model, phase=phase, pid=child.pid, counts=counts(model, phase))
                        current = counts(model, phase)
                        event("RUN_EXIT", model=model, phase=phase, exit_code=child.returncode, counts=current)
                        if current["successful"] == current["planned"]:
                            break
                        tail = log.read_text(encoding="utf-8", errors="replace")[-12000:]
                        if any(t in tail for t in ("Frozen software changed", "Frozen input changed", "Locked experiment file changed", "Execution authorization mismatch", "HTTP 401", "HTTP 403")):
                            raise RuntimeError("Integrity/authentication stop; inspect " + str(log))
                        stalled = stalled + 1 if current["successful"] <= before else 0
                        if stalled >= 3:
                            raise RuntimeError("Three consecutive no-progress attempts")
                        time.sleep(60)
            rows = []
            for model in models():
                for name in (core_id(model), quality_id(model)):
                    path = ROOT / "outputs/evaluations" / name / "all_results.jsonl"
                    rows.extend(json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip())
            from canadianness_eval.research_exports import table, add_sheet
            from openpyxl import Workbook
            final = STATE / "final_results"
            final.mkdir(exist_ok=True)
            table(final / "all_nine_metric_results", rows)
            summaries = []
            for model in models():
                for metric in [f"M{i}" for i in range(1, 8)] + ["correctness", "completeness"]:
                    selected = [r for r in rows if r.get("evaluated_model", r.get("model_variant")) == model and r.get("evaluation_metric", r.get("metric_id")) == metric and r["status"] == "SUCCESS"]
                    summaries.append(dict(model=model, metric=metric, successful=len(selected), mean_score=sum(r["score"] for r in selected)/len(selected) if selected else None))
            table(final / "metric_summaries", summaries)
            book = Workbook()
            book.remove(book.active)
            add_sheet(book, "Nine metric results", rows)
            add_sheet(book, "Metric summaries", summaries)
            book.save(final / "four_models_nine_metrics.xlsx")
            write_json(STATE / "completion.json", dict(timestamp=now(), successful=13304, models=list(models())))
            event("COMPLETE", successful=13304)
        except Exception as exc:
            event("SUPERVISOR_STOPPED", error=str(exc))
            raise
        finally:
            if sys.platform == "win32":
                ctypes.windll.kernel32.SetThreadExecutionState(0x80000000)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["prepare", "supervise", "core", "quality", "status"])
    parser.add_argument("--model")
    args = parser.parse_args()
    if args.command == "prepare":
        prepare()
    elif args.command == "supervise":
        supervise()
    elif args.command == "core":
        from canadianness_eval.concurrent_research import execute
        path = CONFIG / core_id(args.model)
        sys.exit(execute(path / "experiment.json", path / "execution_approval.json"))
    elif args.command == "quality":
        configure_quality()
        sys.exit(quality.execute(args.model))
    else:
        print(json.dumps({m: {p: counts(m, p) for p in ("core", "quality")} for m in models()}))
