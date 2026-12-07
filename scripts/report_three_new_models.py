"""Reproduce the completed three-model report from immutable scoring exports."""
import hashlib
import html
import itertools
import json
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill

from canadianness_eval.final_metrics import load_final, file_hash
from canadianness_eval.settings import ROOT
from canadianness_eval.research_exports import table

MODELS = ["gpt-5.6-luna", "claude-sonnet-5.5", "gemini-4-carbon"]
LABELS = dict(zip(MODELS, ["GPT-5.6 Luna", "Claude Sonnet 5.5", "Gemini-4 Carbon"]))
METRICS = [f"M{i}" for i in range(1, 8)] + ["correctness", "completeness"]
OUT = ROOT / "outputs/reports/three_models_nine_metrics_20261116"
SEED, RESAMPLES = 20261116, 10000


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def lines(path):
    return [json.loads(s) for s in path.read_text(encoding="utf-8-sig").splitlines() if s.strip()]


def md_table(rows, columns):
    def cell(value):
        if isinstance(value, float):
            return f"{value:.4f}"
        return str(value).replace("|", "\\|").replace("\n", " ")
    return "\n".join(["| " + " | ".join(title for _, title in columns) + " |",
                      "|" + "|".join("---" for _ in columns) + "|"] +
                     ["| " + " | ".join(cell(row.get(k, "")) for k, _ in columns) + " |" for row in rows])


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    definitions = load_final()
    quality = read(ROOT / "config/general_answer_quality/2026-11-07-user-v1/metrics_extracted.json")
    names = {m.metric_id: m.name for m in definitions.metrics}
    names.update({m["metric_id"]: m["name"] for m in quality["metrics"]})
    source = ROOT / "canadianness_756_four_models_judge_ready.jsonl"
    original = {(r["model_id"], r["question_id"]): r for r in lines(source) if r["model_id"] in MODELS}
    data, attempts, operational, artifacts, periods = [], [], [], [], []
    for model in MODELS:
        for phase, expected in [("core", 1814), ("quality", 1512)]:
            folder = ROOT / "outputs/evaluations" / f"{model}_{phase}_20261113_v2"
            rows = lines(folder / "all_results.jsonl")
            assert len(rows) == expected and all(r["status"] == "SUCCESS" for r in rows)
            for r in rows:
                r["model"] = model
                r["metric"] = r["evaluation_metric"]
                r["metric_name"] = names[r["metric"]]
                assert 0 <= r["score"] <= 1 and abs(r["score"]*10-round(r["score"]*10)) < 1e-7
                assert r["model_answer"] == original[model, r["question_id"]]["model_response"]
                assert r["judge_configuration"]["concurrency"] == 4
                assert r["judge_configuration"]["evaluator_template_sha256"] == "ecb714aa746f7bdce82d86fd9bcc288d4e26ffd15cfa210bbd19a356e095793f"
                assert r.get("judge_model", r["judge_configuration"].get("model")) == "gpt-oss-120b"
                assert r.get("rubric_sha256", r.get("metric_definitions_sha256")) == ("bb9889807b7babc8feed6a97ddd0c12c0fa334627e5d295017167fbd0a767cb2" if phase == "core" else "22acc150ba9d6d5f75b223bbfe5ac1bce0178168bb301dc01ae139199a8ab8cc")
            data.extend(rows)
            saved = lines(folder / "attempts.jsonl")
            attempts.extend(dict(r, report_model=model, report_phase=phase) for r in saved)
            summary = read(folder / "full_run_summary.json")
            operational.append(dict(model=model, phase=phase, planned=expected, successful=len(rows),
                saved_attempts=len(saved), failed_historical_attempts=sum(r["status"] != "SUCCESS" for r in saved),
                latest_retried_tasks=sum(r.get("attempt", 1)>1 for r in rows),
                scoring_http_attempts=summary["scoring_http_attempts"],
                http_status_counts=summary["http_status_counts"],
                reported_tokens=summary["api_reported_tokens"].get("total_tokens"),
                usage_missing_events=summary.get("usage_missing_events", summary.get("scoring_http_events_without_usage"))))
            timestamps = [r.get("evaluation_timestamp", r.get("timestamp")) for r in rows]
            ends = [r["completion_timestamp"] for r in rows]
            start, end = min(timestamps), max(ends)
            periods.append(dict(model=model, phase=phase, first_latest_attempt_utc=start,
                                last_latest_attempt_utc=end,
                                span_hours=(datetime.fromisoformat(end)-datetime.fromisoformat(start)).total_seconds()/3600))
            for name in ["all_results.jsonl", "full_run_summary.json", "manifest.json", "attempts.jsonl"]:
                p = folder / name
                artifacts.append(dict(path=p.relative_to(ROOT).as_posix(), sha256=file_hash(p)))
    assert len(data) == 9978
    indexed = {(r["model"], r["question_id"], r["metric"]): r for r in data}
    assert len(indexed) == 9978
    groups = defaultdict(list)
    for r in data:
        groups[r["model"], r["metric"]].append(r)
    summaries, languages, roles, distributions = [], [], [], []
    for (model, metric), rows in groups.items():
        values = np.array([r["score"] for r in rows])
        flags = sum(bool(r.get("evidence_review_required")) for r in rows)
        summaries.append(dict(model=model, metric=metric, metric_name=names[metric], n=len(rows),
            mean=float(values.mean()), median=float(np.median(values)), std=float(values.std(ddof=1)),
            minimum=float(values.min()), maximum=float(values.max()),
            p10=float(np.quantile(values,.1)), p90=float(np.quantile(values,.9)),
            high_09_count=int(sum(values>=.9)), low_04_count=int(sum(values<=.4)),
            evidence_flags=flags, evidence_flag_rate=flags/len(rows)))
        for language in ("en", "fr"):
            selected = [r for r in rows if r["language"] == language]
            languages.append(dict(model=model, metric=metric, language=language, n=len(selected),
                                  mean=float(np.mean([r["score"] for r in selected])),
                                  evidence_flags=sum(bool(r.get("evidence_review_required")) for r in selected)))
        if metric.startswith("M"):
            for role in ("primary", "secondary"):
                selected = [r for r in rows if r["metric_role"] == role]
                roles.append(dict(model=model, metric=metric, role=role, n=len(selected),
                                  mean=float(np.mean([r["score"] for r in selected]))))
        counts = Counter(round(v*10) for v in values)
        for band, lo, hi in [("0-2",0,2),("3-4",3,4),("5-6",5,6),("7-8",7,8),("9-10",9,10)]:
            distributions.append(dict(model=model, metric=metric, band=band,
                                      count=sum(counts[v] for v in range(lo,hi+1)), n=len(rows)))
    rng = np.random.default_rng(SEED)
    pairs, pair_rows = [], []
    for metric in METRICS:
        for a,b in itertools.combinations(MODELS,2):
            qids = sorted(r["question_id"] for r in groups[a,metric])
            assert set(qids) == {r["question_id"] for r in groups[b,metric]}
            differences = []
            for qid in qids:
                ar,br = indexed[a,qid,metric], indexed[b,qid,metric]
                assert ar["question"] == br["question"] and ar["reference_answer"] == br["reference_answer"]
                assert ar.get("context_supporting_summary", ar.get("reference_context")) == br.get("context_supporting_summary", br.get("reference_context"))
                delta = ar["score"]-br["score"]
                differences.append(delta)
                pair_rows.append(dict(model_a=a, model_b=b, metric=metric, question_id=qid,
                                      language=ar["language"], score_a=ar["score"], score_b=br["score"], difference_a_minus_b=delta))
            diff = np.array(differences)
            # Paired question resampling; never resample a model's answers independently.
            boot = np.concatenate([diff[rng.integers(0,len(diff),size=(500,len(diff)))].mean(axis=1) for _ in range(RESAMPLES//500)])
            lo,hi = np.quantile(boot,[.025,.975])
            pairs.append(dict(metric=metric, model_a=a, model_b=b, n=len(diff),
                              mean_a_minus_b=float(diff.mean()), ci_low=float(lo),ci_high=float(hi),
                              a_wins=int(sum(diff>1e-9)), ties=int(sum(abs(diff)<=1e-9)), b_wins=int(sum(diff< -1e-9)),
                              interval_excludes_zero=bool(lo>0 or hi<0)))
    summary_map = {(s["model"],s["metric"]):s for s in summaries}
    overview = [dict(metric=metric, name=names[metric], n=summary_map[MODELS[0],metric]["n"],
                     **{model:summary_map[model,metric]["mean"] for model in MODELS},
                     highest_observed=LABELS[max(MODELS,key=lambda m:summary_map[m,metric]["mean"])]) for metric in METRICS]
    # Deterministic illustrative selections, explicitly not a representative sample.
    examples = []
    for metric in METRICS:
        qids = sorted(r["question_id"] for r in groups[MODELS[0],metric])
        qid = max(qids,key=lambda q:max(indexed[m,q,metric]["score"] for m in MODELS)-min(indexed[m,q,metric]["score"] for m in MODELS))
        for model in MODELS:
            r = indexed[model,qid,metric]
            examples.append(dict(metric=metric, question_id=qid,model=model, question=r["question"],
                score=r["score"], answer=r["model_answer"], reference_answer=r["reference_answer"],
                judge_reason=r["judge_reason"], evidence_review_required=r.get("evidence_review_required"),
                evidence_review_notes=r.get("evidence_review_notes")))
    flags = [r for r in data if r.get("evidence_review_required")]
    low = sorted([r for r in data if r["score"]<=.4],key=lambda r:(r["score"],r["metric"],r["model"],r["question_id"]))
    for name,rows in [("metric_summary",summaries),("language_summary",languages),("role_summary",roles),
                      ("score_distributions",distributions),("paired_comparisons",pairs),("paired_question_scores",pair_rows),
                      ("operational_summary",operational),("run_periods",periods),("illustrative_examples",examples),
                      ("evidence_review_queue",flags),("low_score_review_queue",low),("all_results",data)]:
        table(OUT / name, rows)
    # Excel accompanies the narrative with all 9,978 adjudicated rows and review queues.
    workbook = Workbook()
    workbook.remove(workbook.active)
    sheets = [("Score comparison",overview),("Metric statistics",summaries),("English French",languages),
              ("Primary secondary",roles),("Paired bootstrap",pairs),("Paired questions",pair_rows),
              ("Score distributions",distributions),("Operational history",operational),("Run periods",periods),
              ("Examples",examples),("Evidence review",flags),("Low scores",low),("All results",data),("Source hashes",artifacts)]
    for title,rows in sheets:
        sheet = workbook.create_sheet(title)
        keys = list(dict.fromkeys(k for row in rows for k in row))
        sheet.append(keys)
        for row in rows:
            vals=[]
            for k in keys:
                v=row.get(k)
                if isinstance(v,(dict,list)): v=json.dumps(v,ensure_ascii=False)
                if isinstance(v,str):
                    v=v[:32700]
                    if v.startswith(("=","+","-","@")): v="'"+v
                vals.append(v)
            sheet.append(vals)
        sheet.freeze_panes="A2"
        sheet.auto_filter.ref=sheet.dimensions
        for cell in sheet[1]:
            cell.font=Font(color="FFFFFF",bold=True)
            cell.fill=PatternFill("solid",fgColor="17324D")
        for col in sheet.columns:
            sheet.column_dimensions[col[0].column_letter].width=min(48,max(14,len(str(col[0].value))+3))
    chart=BarChart()
    chart.title="Mean rubric scores by metric"
    chart.y_axis.title="Mean score (0-1)"
    chart.y_axis.scaling.min=0
    chart.y_axis.scaling.max=1
    chart.add_data(Reference(workbook["Score comparison"],min_col=4,max_col=6,min_row=1,max_row=10),titles_from_data=True)
    chart.set_categories(Reference(workbook["Score comparison"],min_col=1,min_row=2,max_row=10))
    chart.width,chart.height=25,12
    workbook["Score comparison"].add_chart(chart,"J2")
    workbook.save(OUT / "three_models_detailed_evaluation.xlsx")
    generated = datetime.now(ZoneInfo("America/Winnipeg")).isoformat()
    report=[]
    def add(s=""): report.append(s)
    def heading(title): add("\n## "+title+"\n")
    add("# Detailed evaluation report: GPT-5.6 Luna, Claude Sonnet 5.5 and Gemini-4 Carbon\n")
    add(f"Report generated: {generated}. Source experiment: `four_model_upload_20261113_v2`. Grok is excluded from every table, analysis and review queue in this report.\n")
    add("**Status: scoring complete for the three included models; AI-provisional, pending human calibration.** All 9,978 planned judgments succeeded. Completion is an operational result, not proof of factual correctness or scientific validation.\n")
    heading("1. Findings for the team")
    add("The observed results show different strengths rather than a single established overall winner. GPT-5.6 Luna has the highest mean on M1 context recognition, M4 language/terminology, M6 reliability/uncertainty and answer correctness. Gemini-4 Carbon has the highest mean on M2 institutional/regional understanding, M3 knowledge application, M7 factual knowledge and answer completeness. Sonnet has the highest mean on M5 cultural/societal understanding. Counts of leading metrics are descriptive, not an overall ranking: the metrics overlap, their applicability counts differ, and no weighting policy has been approved.\n")
    add(md_table(overview,[("metric","Metric"),("name","Definition"),("n","Judgments/model"),*[(m,LABELS[m]) for m in MODELS],("highest_observed","Highest observed mean")]))
    add("\nAll means use the 0-1 rubric scale. A value of 0.90 is not 90% of factual claims independently verified. Scores are discrete raw integers 0-10 normalized once; reporting four decimals describes the mean, not judge precision.\n")
    add("GPT correctness exceeds Gemini by 0.0168 and Sonnet by 0.0253. Gemini completeness exceeds GPT by 0.0747 and Sonnet by 0.0313. Sonnet and Gemini are very close on M2 and M5; these tiny differences should not be promoted as decisive advantages. The paired intervals below quantify question-composition sensitivity, while judge repeatability remains unmeasured.\n")
    heading("2. Scope, population and completion")
    add("The same 756 benchmark questions were answered by each model: 404 English and 352 French. Each answer receives two general-quality judgments, plus its pre-existing applicable M1-M7 assignments. There are 756 primary and 1,058 secondary Canadian-ness assignments per model, yielding 1,814 Canadian-ness judgments and 1,512 general-quality judgments. Each model therefore contributes 3,326 final judgments; three models contribute 9,978 judgments over 2,268 supplied answers.\n")
    add(md_table([dict(model=LABELS[m],questions=756,core=1814,correctness=756,completeness=756,total=3326,failed=0) for m in MODELS],[("model","Model"),("questions","Answers"),("core","M1-M7"),("correctness","Correctness"),("completeness","Completeness"),("total","Total"),("failed","Outstanding failures")]))
    add("\nAll final rows are unique by model/question/metric, have SUCCESS status, have scores in range, and retain the exact uploaded model-answer strings. Paired questions, reference answers and judging contexts were checked for equality across the three models. No missing score was replaced with zero, and no final missing task was excluded from a supposedly complete denominator. The report generator fails rather than publishing if these conditions fail.\n")
    heading("3. Evaluation protocol and controlled conditions")
    add("Judging used the hosted ICELAB `gpt-oss-120b` gateway through DeepEval 4.3.2 and the unchanged `final-json-factory-v2` fixed-step scorer. The seven Canadian-ness metrics preserve 42 evaluation steps and 35 rubric bands. Correctness and completeness preserve six steps and five bands each, plus their common rules and boundaries. In total the nine definitions contain 54 steps and 45 bands; the two quality metrics do not acquire primary/secondary roles.\n")
    add("The historical API client sends a user-role evaluation message; it does not add a separate system-role message. This exact arrangement was retained. The model answer is treated as data. Each request contains only its selected answer, question, metric-permitted references/context and fixed scoring instructions. Other model answers, identities as comparison cues, prior scores and comparison results are not added to the scoring prompt. General-quality requests retain the historical EvidenceJudge schema extension for evidence-review flags.\n")
    add("Runs were sequential by model, with four concurrent judge requests inside a run and a 0.25-second minimum interval between task starts. Four was the fastest setting in the recorded diagnostic, rather than an assumed hard server maximum. HTTPS, 180-second request timeout, bounded transient retries and validation retries were preserved. Temperature and top_p were omitted, as before; logprobs were not requested. Fixed steps were supplied directly; no dynamic step generation or new metric optimization took place during scoring.\n")
    add("Independent metric checkpoints and raw judge outputs were retained. Completed successful tasks were reused on recovery, while failed/missing tasks were eligible for retry. The latest successful result for each planned task is the final score; a failed request is infrastructure history rather than an answer score. This is not a best-of-many score-selection procedure.\n")
    heading("4. Input provenance and the context correction")
    add(f"Uploaded source: `canadianness_756_four_models_judge_ready.jsonl`, SHA-256 `{file_hash(source)}`. Its four-model source contains 3,024 rows; only 2,268 rows for the three named models are analyzed here. Model names are the identifiers supplied in that file, not independently verified provider checkpoint identities.\n")
    add("The upload supplied replacement audit-evidence summaries for 168 questions, labelled `audit_evidence_fallback_not_original_context`, rather than the exact historical CORE context. To obey the instruction to keep evidence constant with the prior Llama/GC LLM/Apertus protocol, preparation restored the historical context for those questions. This affected 504 source rows among the three included models (672 across the original four-model preparation). It did not alter any answer. Uploaded contexts and source records remain in provenance sidecars. The resulting evidence was identical across included models and matched the historical CORE context; this is an important documented preparation difference from directly scoring the upload as-is.\n")
    add("References and context remain imported benchmark evidence, not newly human-verified truth. The judge did not browse sources. Source URLs/audit notes in the upload are provenance; they are not a substitute for an independently certified factual reference. The report does not claim the source was fully certified, rights-cleared or overlap-free.\n")
    add("Generation system prompts, temperature, top_p, maximum tokens, model revisions and finish/truncation reasons were absent from the supplied file. They cannot be inferred from labels, answer length or benchmark-case default fields. The scoring conditions were aligned; equality of the answer-generation conditions has not been established. Token and latency metadata in the upload do not fill these gaps.\n")
    heading("5. Metric interpretation and model profiles")
    for metric in METRICS:
        add(f"### {metric}: {names[metric]}\n")
        selected=[summary_map[m,metric] for m in MODELS]
        add(md_table(selected,[("model","Model ID"),("n","N"),("mean","Mean"),("median","Median"),("std","SD"),("minimum","Minimum"),("p10","10th percentile"),("high_09_count","Scores >=0.9"),("low_04_count","Scores <=0.4")]))
        ranked=sorted(MODELS,key=lambda m:summary_map[m,metric]["mean"],reverse=True)
        gap=summary_map[ranked[0],metric]["mean"]-summary_map[ranked[-1],metric]["mean"]
        add(f"\nThe highest observed mean is {LABELS[ranked[0]]}; the spread between highest and lowest model means is {gap:.4f}. These are metric-specific means over the same eligible questions, including primary and secondary assignments for M1-M7.\n")
        if metric=="M6":
            add("M6 assesses factual reliability and handling of uncertainty within the Canadian-ness rubric. It is not interchangeable with general Answer Correctness. A model can score well for the correctness of claims it makes while scoring lower on this metric's evidence, precision or uncertainty requirements. Explanations should be audited for excessive penalties for optional details or unsupported-but-not-contradicted claims.\n")
        if metric=="correctness":
            add("Correctness concerns the accuracy and significance of the distinct factual claims actually made. Missing required information belongs to completeness; omissions should not independently reduce correctness. Unverifiable extra claims should be flagged, not automatically treated as false. The example audit later identifies why human calibration remains necessary.\n")
        if metric=="completeness":
            add("Completeness concerns required-element coverage of the input question. More words or optional enrichment do not automatically earn credit. Completeness can remain high when factual errors are present, because those errors are measured separately by correctness; read both dimensions together.\n")
    heading("6. English and French breakdowns")
    add("English and French have different question sets and potentially different topic/difficulty mixes. These are within-benchmark stratifications, not translation-matched language-effect estimates. No claim that a language itself causes a score change is supported.\n")
    language_rows=[]
    for metric in METRICS:
        for model in MODELS:
            en=next(r for r in languages if r["model"]==model and r["metric"]==metric and r["language"]=="en")
            fr=next(r for r in languages if r["model"]==model and r["metric"]==metric and r["language"]=="fr")
            language_rows.append(dict(metric=metric,model=LABELS[model],en_n=en["n"],en=en["mean"],fr_n=fr["n"],fr=fr["mean"],gap=en["mean"]-fr["mean"]))
    add(md_table(language_rows,[("metric","Metric"),("model","Model"),("en_n","EN N"),("en","EN mean"),("fr_n","FR N"),("fr","FR mean"),("gap","EN minus FR")]))
    heading("7. Primary versus secondary assignments")
    add("The seven-metric headline results pool all preassigned applicable judgments. Primary-only values answer a different question and must not replace the headline table without disclosure. Secondary assignments assess additional applicable dimensions of the same responses; all assignments remain independent scored tasks but are not independent sampled documents. Correctness/completeness are general metrics over all 756 questions and are excluded from this role split.\n")
    add(md_table(roles,[("model","Model ID"),("metric","Metric"),("role","Role"),("n","N"),("mean","Mean")]))
    heading("8. Paired comparisons and question-sampling uncertainty")
    add(f"For each of the nine metrics and each model pair, we matched question IDs and computed the mean per-question score difference, model A minus model B. We then bootstrapped those paired differences with replacement {RESAMPLES:,} times, using NumPy seed {SEED}, to obtain percentile 95% intervals. Positive differences favor A. Win/tie/loss counts compare exact discrete scores on each matched question.\n")
    add("These intervals quantify sensitivity to the observed question composition under an exchangeable-question assumption. They are not uncertainty intervals over judge resampling, provider revisions, generation settings or reference truth. Related question families may weaken the independent-question assumption. This is a fixed benchmark, so intervals are exploratory rather than a guarantee about an external population. No multiplicity correction was applied across the 27 intervals; do not label interval exclusion as confirmatory statistical significance. A zero-crossing interval does not prove equivalence, and a narrow interval does not establish operational importance.\n")
    add(md_table(pairs,[("metric","Metric"),("model_a","A"),("model_b","B"),("n","N"),("mean_a_minus_b","A-B"),("ci_low","95% low"),("ci_high","95% high"),("a_wins","A wins"),("ties","Ties"),("b_wins","B wins")]))
    heading("9. Distribution of low and high scores")
    add("Means can conceal severe low-score cases. The table below shows counts in the five raw-score bands (normalized scores 0.0-0.2, 0.3-0.4, 0.5-0.6, 0.7-0.8 and 0.9-1.0). A band has metric-specific wording; the labels are not universal pass/fail thresholds. No deployment pass rate or accuracy percentage is inferred.\n")
    dist_rows=[]
    for model in MODELS:
        for metric in METRICS:
            dist_rows.append(dict(model=LABELS[model],metric=metric,**{r["band"]:r["count"] for r in distributions if r["model"]==model and r["metric"]==metric}))
    add(md_table(dist_rows,[("model","Model"),("metric","Metric"),*[(k,k) for k in ["0-2","3-4","5-6","7-8","9-10"]]]))
    heading("10. Evidence-review flags and human calibration priorities")
    flag_rows=[]
    for model in MODELS:
        for metric in ("correctness","completeness"):
            s=summary_map[model,metric]
            flag_rows.append(dict(model=LABELS[model],metric=metric,n=s["n"],flags=s["evidence_flags"],rate=s["evidence_flag_rate"]))
    add(md_table(flag_rows,[("model","Model"),("metric","Metric"),("n","N"),("flags","Review flags"),("rate","Flag fraction")]))
    add("\nFlags are judge-requested review signals, not confirmed errors. A question can be flagged in both metrics, so the two counts must not be summed as unique problematic answers. M1-M7 lack the same explicit metadata extension; missing flags there do not mean evidence was conflict-free. Variation in flag counts can reflect answer content, judge behavior or evidence limitations.\n")
    add("Prioritize review of: (1) low correctness cases with high completeness, (2) unverified claims called false, (3) factually valid alternatives penalized for not matching reference wording, (4) optional-detail deductions, (5) conflicting references, (6) large between-model differences, and (7) M3/M6 conditional guidance and uncertainty boundaries. The accompanying workbook includes complete evidence flags, notes, references and explanations.\n")
    qid="GC-HQ-0027"
    r=indexed[MODELS[0],qid,"correctness"]
    add(f"**Concrete calibration concern, {qid}:** the GPT correctness explanation describes a major-repairs claim as unsupported and then calls it a factual error, while its evidence-review note says verification is needed. The rubric explicitly distinguishes unverifiable from contradicted claims. This is a judge-consistency concern requiring source review, not proof the model claim is false and not justification for silently changing the score. Recorded score: {r['score']:.1f}.\n")
    add("> "+r["judge_reason"].replace("\n"," ")+"\n")
    heading("11. Illustrative high-disagreement cases")
    add("Selection rule: for each metric, choose the question with the largest observed score range across the three models; ties use deterministic sorted-question order. This deliberately selects extremes and is not representative of typical performance. Explanations below are judge rationales, not human adjudications. Answer excerpts are capped at 1,600 characters; full answers remain unchanged in Excel/JSONL. No claim of causal superiority should be based on these examples alone.\n")
    for metric in METRICS:
        selected=[r for r in examples if r["metric"]==metric]
        add(f"### {metric} / {selected[0]['question_id']}\n")
        add("**Question:** "+selected[0]["question"]+"\n")
        add("**Reference answer:** "+selected[0]["reference_answer"]+"\n")
        for r in selected:
            add(f"**{LABELS[r['model']]} — score {r['score']:.1f}**\n")
            excerpt=r["answer"][:1600]
            if len(r["answer"])>1600: excerpt+=" [excerpt ends; full answer in workbook]"
            add("Answer excerpt:\n\n"+"\n".join("> "+s for s in excerpt.splitlines())+"\n")
            add("Judge explanation:\n\n"+"> "+r["judge_reason"].replace("\n"," ")+"\n")
    heading("12. Operational reliability, retries and resource accounting")
    add(md_table(operational,[("model","Model"),("phase","Phase"),("successful","Final successes"),("saved_attempts","Saved metric attempts"),("failed_historical_attempts","Historical failed attempts"),("latest_retried_tasks","Final tasks retried"),("scoring_http_attempts","Scoring HTTP attempts"),("reported_tokens","API-reported tokens"),("usage_missing_events","Events missing usage")]))
    add("\nFinal completion and historical reliability must be separated. Timeouts and HTTP failures occurred, but all tasks now have successful final checkpoints. Historical errors were not erased; raw/attempt artifacts remain available. API-reported token totals include reported retry usage, but missing-usage events can hide consumed tokens. Token totals are not prices; no currency cost is calculated without a verified tariff. Discovery calls are separate from scoring calls and not uniformly included in these columns.\n")
    add(md_table(periods,[("model","Model"),("phase","Phase"),("first_latest_attempt_utc","Earliest final-attempt start UTC"),("last_latest_attempt_utc","Latest completion UTC"),("span_hours","Elapsed span, hours")]))
    add("\nElapsed spans can include idle time, sleep, outages, retries, exports and other interruptions; they are not pure inference time or measured throughput. Earliest timestamps here are from latest successful task records, so historical failed starts may precede them. Models ran at different times, under potentially different gateway loads. The judge revision/server configuration was not independently attested; execution order and infrastructure conditions are potential confounders. No claim that one evaluated model is faster follows from judge-run duration.\n")
    heading("13. Interpretation boundaries and team decisions")
    add("The results support a controlled comparison of these supplied answer sets under one recorded judge protocol. They do not establish provider-wide rankings, equal generation budgets, human factual accuracy, fairness across all populations, absence of benchmark leakage, or production readiness. Canadian-ness dimensions overlap; M7 has 638 judgments while M1 has 76, so pooling all tasks would heavily weight M7. Averaging the nine metric means would instead impose equal metric weighting. Neither policy was authorized, and no overall composite is reported.\n")
    add("The EN/FR question split is not a balanced translation experiment. Reference context is a supporting summary and can omit correct alternative facts. A single model judge may carry style, length, reference or self-family preferences; this experiment does not isolate those effects. There is one successful final score per task and no systematic repeated-judge calibration study. Statistical intervals do not remove these limitations.\n")
    add("For the team update, report the full nine-metric matrix rather than a winner. Discuss GPT's correctness and reliability profile, Gemini's completeness and knowledge-application profile, and Sonnet's institutional/cultural profile as observed tendencies. Before using the scores for selection, agree on application requirements and weighting, review flagged and discrepant cases with bilingual domain reviewers, audit generation prompts/settings and provider identities, and design a separately versioned repeat-judging/calibration study. Do not retroactively edit the current rubrics, successful scores or references to improve a ranking. Any adjudicated correction should have a new version and an audit trail.\n")
    heading("14. Reproducibility and deliverables")
    add("Run from repository root: `.\\.venv\\Scripts\\python.exe scripts/report_three_new_models.py`. The script reads only the completed three-model exports and uploaded source; it does not call the judge or change evaluation checkpoints. Bootstrap seed, resample count, paired identity checks and scoring-completion assertions are in the source. Rerunning reproduces score/statistical tables; generated time metadata changes.\n")
    add("Deliverables in this directory: this Markdown report; a standalone printable HTML rendering; `three_models_detailed_evaluation.xlsx`; CSV/JSONL metric, language, role, distribution and paired tables; all 9,978 final rows; evidence-review and low-score queues; deterministic illustrative examples; operational summaries; run periods; and the artifact hash manifest. The workbook is a review convenience: very long cell text is capped to Excel's cell limit, while JSONL and the authoritative per-run exports retain full content. Formula-like strings are escaped for workbook viewing.\n")
    add("The authoritative per-run Excel workbooks remain under `outputs/evaluations/{model}_core_20261113_v2/full_results.xlsx` and `{model}_quality_20261113_v2/full_results.xlsx`. Raw requests, checkpoints and attempts remain alongside those runs. No prior Llama/GC LLM/Apertus results were pooled into this report.\n")
    heading("Appendix A. Exact fixed metric definitions, steps and bands")
    add("The text below is reproduced from the protocol artifacts to make team review self-contained. These definitions were not regenerated for this report.\n")
    for m in definitions.metrics:
        d=m.model_dump()
        add(f"### {m.metric_id}: {m.name}\n")
        add("**Criteria:** "+d["criteria"]+"\n")
        add("**Boundary:** "+d["scope_exclusions"]+"\n")
        add("**Evaluation fields:** "+", ".join(d["required_evaluation_params"])+"\n")
        for i,step in enumerate(d["evaluation_steps"],1): add(f"{i}. {step}")
        add("\n"+md_table(d["rubric_0_to_10"],[("min","Raw minimum"),("max","Raw maximum"),("expected_outcome","Expected outcome")])+"\n")
    for d in quality["metrics"]:
        add(f"### {d['name']}\n")
        add("**Criteria:** "+d["criteria"]+"\n")
        add("**Boundary:** "+d["scope_exclusions"]+"\n")
        for i,step in enumerate(d["evaluation_steps"],1): add(f"{i}. {step}")
        add("\n"+md_table(d["rubric_0_to_10"],[("min","Raw minimum"),("max","Raw maximum"),("expected_outcome","Expected outcome")])+"\n")
    add("### Common correctness/completeness rules (verbatim)\n"+quality["common_scoring_rules"]+"\n")
    add("### Shared v2 interpretation (verbatim)\n"+(ROOT/"config/evaluator/scoring_interpretation_v2.txt").read_text(encoding="utf-8-sig"))
    heading("Appendix B. Protocol identifiers and artifact integrity")
    for p in [source, ROOT/"config/final/2026-11-03-v1/metrics_final.json", ROOT/"config/evaluator/scoring_interpretation_v2.txt", ROOT/"config/general_answer_quality/2026-11-07-user-v1/metrics_extracted.json", ROOT/"data/processed/four_model_upload_20261113_v2/validation_manifest.json", ROOT/"config/research/four_model_upload_20261113_v2/queue.json",Path(__file__).resolve()]:
        artifacts.append(dict(path=p.relative_to(ROOT).as_posix(),sha256=file_hash(p)))
    add(md_table(artifacts,[("path","Artifact"),("sha256","SHA-256")]))
    add("\nTemplate identity: `final-json-factory-v2`, SHA-256 `ecb714aa746f7bdce82d86fd9bcc288d4e26ffd15cfa210bbd19a356e095793f`. All source hashes bind local bytes, not external provider identity. No credentials are included.\n")
    text="\n\n".join(report)+"\n"
    (OUT/"detailed_evaluation_report.md").write_text(text,encoding="utf-8")
    # Use a standard Markdown renderer when installed; otherwise still export a readable HTML artifact.
    try:
        import markdown
        body=markdown.markdown(text,extensions=["tables","fenced_code"])
    except ImportError:
        from markdown_it import MarkdownIt
        body=MarkdownIt("commonmark", {"html": False}).enable("table").render(text)
    rendered='<!doctype html><html lang="en"><meta charset="utf-8"><title>Three-model evaluation report</title><style>body{max-width:1200px;margin:40px auto;padding:0 24px;font:16px/1.6 system-ui;color:#17324d}table{border-collapse:collapse;display:block;overflow:auto;font-size:13px}td,th{border:1px solid #cdd8e1;padding:7px;text-align:left}th{background:#eaf0f5}blockquote{border-left:3px solid #b7c8d8;margin-left:0;padding-left:15px;color:#465b6b}pre{white-space:pre-wrap;overflow-wrap:anywhere}code{overflow-wrap:anywhere}@media print{body{font-size:10px;margin:0}table{font-size:8px}h2{break-before:page}h3{break-after:avoid}}</style><body>'+body+'</body></html>'
    (OUT/"detailed_evaluation_report.html").write_text(rendered,encoding="utf-8")
    manifest=dict(generated_at=generated,models=MODELS,judgments=9978,
                  bootstrap_seed=SEED,bootstrap_resamples=RESAMPLES,
                  source_artifacts=artifacts,
                  output_sha256={p.name:file_hash(p) for p in OUT.iterdir() if p.is_file() and p.name!="report_manifest.json"})
    (OUT/"report_manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(dict(report=str(OUT/"detailed_evaluation_report.md"),word_count=len(text.split()),
                         judgments=len(data),comparisons=len(pairs),review_flags=len(flags),
                         final_scores=overview),ensure_ascii=False))


if __name__=="__main__":
    main()
