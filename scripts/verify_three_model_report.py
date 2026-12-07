"""Independent report export checks; no judge calls."""
import csv
import json
import math
from pathlib import Path

from openpyxl import load_workbook

from canadianness_eval.final_metrics import file_hash
from canadianness_eval.settings import ROOT


def main():
    path = ROOT / "outputs/reports/three_models_nine_metrics_20261116"
    rows = [json.loads(line) for line in (path / "metric_summary.jsonl").read_text(encoding="utf-8").splitlines()]
    assert len(rows) == 27 and sum(r["n"] for r in rows) == 9978
    assert not any("grok" in r["model"] for r in rows)
    checks = 0
    for model in ("gpt-5.6-luna", "claude-sonnet-5.5", "gemini-4-carbon"):
        for phase in ("core", "quality"):
            name = "all_metric_summaries.csv" if phase == "core" else "metric_summaries.csv"
            source = ROOT / "outputs/evaluations" / f"{model}_{phase}_20261113_v2" / name
            with source.open(encoding="utf-8-sig") as handle:
                for row in csv.DictReader(handle):
                    expected_group = "evaluated_model/evaluation_metric" if phase == "core" else "evaluation_metric"
                    if row["grouping"] != expected_group:
                        continue
                    selected = next(r for r in rows if r["model"] == model and r["metric"] == row["evaluation_metric"])
                    assert math.isclose(selected["mean"], float(row.get("mean", row.get("mean_score"))), abs_tol=1e-12)
                    checks += 1
    book = load_workbook(path / "three_models_detailed_evaluation.xlsx", read_only=True)
    assert book["All results"].max_row == 9979
    assert book["Paired bootstrap"].max_row == 28
    assert book["Score comparison"].max_row == 10
    assert book["Evidence review"].max_row == 309
    book.close()
    pairs = [json.loads(line) for line in (path / "paired_comparisons.jsonl").read_text(encoding="utf-8").splitlines()]
    assert all(r["a_wins"] + r["ties"] + r["b_wins"] == r["n"] for r in pairs)
    distributions = [json.loads(line) for line in (path / "score_distributions.jsonl").read_text(encoding="utf-8").splitlines()]
    for summary in rows:
        assert sum(r["count"] for r in distributions if r["model"] == summary["model"] and r["metric"] == summary["metric"]) == summary["n"]
    manifest = json.loads((path / "report_manifest.json").read_text(encoding="utf-8"))
    for name, expected in manifest["output_sha256"].items():
        assert file_hash(path / name) == expected
    for source in manifest["source_artifacts"]:
        assert file_hash(ROOT / source["path"]) == source["sha256"]
    page = (path / "detailed_evaluation_report.html").read_text(encoding="utf-8")
    result = dict(status="PASS", original_summary_checks=checks, final_judgments=9978,
                  paired_comparisons=len(pairs), html_tables=page.count("<table>"),
                  grok_excluded=True, all_output_and_source_hashes_verified=True)
    (path / "verification.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
