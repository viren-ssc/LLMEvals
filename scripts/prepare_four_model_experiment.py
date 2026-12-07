"""Snapshot the historical protocol before the new four-model upload arrives."""

import json
from datetime import UTC, datetime

from canadianness_eval.calibration.factory import template_metadata
from canadianness_eval.final_metrics import FINAL_JSON, SOURCE_JSON, file_hash, load_final
from canadianness_eval.research_run import CODE_FILES, RUBRIC_SHA, TEMPLATE_SHA
from canadianness_eval.settings import ROOT, Settings
from canadianness_eval.general_quality_run import SOURCE as QUALITY_SOURCE, CONFIG as QUALITY_CONFIG, extract_definitions


def main():
    target = ROOT / "config/research/four_model_upload_20261113_v2"
    settings = Settings.load()
    settings.require_key()
    metadata = template_metadata()
    assert file_hash(FINAL_JSON) == file_hash(SOURCE_JSON) == RUBRIC_SHA
    assert metadata["evaluator_template_sha256"] == TEMPLATE_SHA
    baseline_paths = [
        ROOT / f"config/research/{model}_cleaned_responses_c4_20261107_v2/experiment.json"
        for model in ("llama", "gc_llm", "apertus")
    ]
    baselines = [json.loads(path.read_text(encoding="utf-8")) for path in baseline_paths]
    judge = baselines[0]["judge"]
    for plan in baselines:
        assert plan["judge"] == judge
        assert plan["rubric_sha256"] == RUBRIC_SHA
        assert plan["evaluator_template_sha256"] == TEMPLATE_SHA
    assert settings.base == judge["endpoint"]
    assert settings.timeout == judge["timeout_seconds"]
    assert settings.model in ("auto", judge["model"])
    config = load_final()
    steps = sum(len(metric.evaluation_steps) for metric in config.metrics)
    bands = sum(len(metric.rubric_0_to_10) for metric in config.metrics)
    assert (len(config.metrics), steps, bands) == (7, 42, 35)
    quality_path = QUALITY_CONFIG / "metrics_extracted.json"
    quality = json.loads(quality_path.read_text(encoding="utf-8"))
    assert quality == extract_definitions()
    assert file_hash(quality_path) == "22acc150ba9d6d5f75b223bbfe5ac1bce0178168bb301dc01ae139199a8ab8cc"
    assert file_hash(QUALITY_SOURCE) == "4d4c49fcba9666b22676bc36f408dd71676621873c148c038d49eb0d72d88294"
    assert [m["metric_id"] for m in quality["metrics"]] == ["correctness", "completeness"]
    assert all(len(m["evaluation_steps"]) == 6 and len(m["rubric_0_to_10"]) == 5 for m in quality["metrics"])
    files = set(CODE_FILES + [
        "src/canadianness_eval/concurrent_research.py",
        "config/evaluator/execution_defaults.json",
        "config/evaluator/scoring_interpretation_v2.txt",
        str(FINAL_JSON.relative_to(ROOT).as_posix()),
        str(SOURCE_JSON.relative_to(ROOT).as_posix()),
        "data/processed/llama_756_v1/all_cases.jsonl",
        "src/canadianness_eval/general_quality_run.py",
        "src/canadianness_eval/general_quality_setup.py",
        str(quality_path.relative_to(ROOT).as_posix()),
        str(QUALITY_SOURCE.relative_to(ROOT).as_posix()),
    ])
    manifest = dict(
        experiment_id=target.name,
        state="AWAITING_UPLOAD",
        created_at=datetime.now(UTC).isoformat(),
        intended_models=4,
        source_file=None,
        model_names=None,
        user_execution_instruction="I am going to upload a file here that will contain the model responses from 4 other models. Please separate each model's responses for all the benchmark questions and then send the answered benchmark for evaluation to the gpt-oss-120B judge model that we are hosting in the ICELAB. Make sure to keep the sysyem prompt the same as what we used for GC LLM, LLAMA, Apertus. Also make sure that the evaluation steps and rubric are the same and everything is kept constant. Set up the experiment as you wait for me to upload the file",
        rubric_sha256=RUBRIC_SHA,
        **metadata,
        judge=judge,
        prompt_contract="Reuse existing API client and v2 factory unchanged. Historical client sends one user-role evaluation prompt and no separate system-role message; do not introduce one.",
        sampling_contract="Omit temperature, top_p and logprobs exactly as before; server defaults and model revision are not controlled by this client.",
        supplemental_user_instruction="I had also added an answer correctness and answer completeness metric, also include those",
        supersedes="config/research/four_model_upload_20261113_v1/preflight.json",
        metrics=9,
        evaluation_steps=steps + 12,
        rubric_bands=bands + 10,
        general_quality_contract="Reuse exact historical correctness/completeness definitions, common rules, boundaries, EvidenceJudge metadata prompt and fixed-step scorer; both metrics apply to every question, without primary/secondary roles. Keep the original M1-M7 protocol unchanged.",
        metric_task_counts_per_model={"canadianness": 1814, "correctness": 756, "completeness": 756},
        expected_questions_per_model=756,
        expected_tasks_per_model=3326,
        expected_total_tasks=13304,
        expected_languages={"en": 404, "fr": 352},
        expected_roles_per_model={"primary": 756, "secondary": 1058},
        execution_contract="One model run at a time; four workers within each run; isolated checkpoints and outputs; resume failed/missing tasks only.",
        ingestion_contract="Preserve original upload and hash; match every question ID, text, language, reference and metric assignment to CORE; retain exact answer strings, no cleaning or regeneration; exclude other models and prior scores from judge requests.",
        next_steps=[
            "Inspect uploaded format and identify the four model response fields or records.",
            "Validate complete coverage and benchmark agreement; save four distinct answer sets and provenance sidecars.",
            "Create new per-model manifests and record actual user execution authorization without changing historical artifacts.",
            "Verify protocol hashes again, execute with the existing concurrent research engine, export per-model scores/reasons and comparisons.",
        ],
        baseline_manifests={str(path.relative_to(ROOT).as_posix()): file_hash(path) for path in baseline_paths},
        locked_files_sha256={path: file_hash(ROOT / path) for path in sorted(files)},
        live_evaluation_started=False,
        result_label="AI-provisional, pending calibration",
    )
    target.mkdir(parents=True, exist_ok=True)
    path = target / "preflight.json"
    if path.exists():
        previous = json.loads(path.read_text(encoding="utf-8"))
        manifest["created_at"] = previous["created_at"]
        if previous != manifest:
            raise ValueError("Preflight differs; investigate before changing a locked protocol")
    else:
        with path.open("x", encoding="utf-8") as handle:
            json.dump(manifest, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
    print(json.dumps(dict(state=manifest["state"], preflight=str(path), metrics=manifest["metrics"],
                          steps=manifest["evaluation_steps"], bands=manifest["rubric_bands"],
                          expected_total_tasks=manifest["expected_total_tasks"],
                          protocol_matches_all_three_baselines=True,
                          quality_definitions_match_historical_source=True)))


if __name__ == "__main__":
    main()
