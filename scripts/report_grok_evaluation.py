"""Detailed Grok report from completed saved evaluations; no judge calls."""
import csv
import itertools
import json
import math
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
from markdown_it import MarkdownIt
from openpyxl import Workbook, load_workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Font, PatternFill

from canadianness_eval.final_metrics import file_hash, load_final
from canadianness_eval.research_exports import table
from canadianness_eval.settings import ROOT
from report_three_new_models import lines, read, md_table

MODEL = "grok-4.7"
OTHERS = ["gpt-5.6-luna", "claude-sonnet-5.5", "gemini-4-carbon"]
METRICS = [f"M{i}" for i in range(1, 8)] + ["correctness", "completeness"]
OUT = ROOT / "outputs/reports/grok_nine_metrics_20261116"
SEED, RESAMPLES = 20261116, 10000


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    core = load_final()
    quality = read(ROOT / "config/general_answer_quality/2026-11-07-user-v1/metrics_extracted.json")
    names = {m.metric_id: m.name for m in core.metrics}
    names.update({m["metric_id"]: m["name"] for m in quality["metrics"]})
    source = ROOT / "canadianness_756_four_models_judge_ready.jsonl"
    original = {r["question_id"]: r for r in lines(source) if r["model_id"] == MODEL}
    assert len(original) == 756
    records, attempts, operations, hashes = [], [], [], []
    for phase, expected in [("core",1814),("quality",1512)]:
        folder = ROOT / "outputs/evaluations" / f"{MODEL}_{phase}_20261113_v2"
        selected = lines(folder / "all_results.jsonl")
        assert len(selected) == expected and all(r["status"] == "SUCCESS" for r in selected)
        for r in selected:
            r["model"] = MODEL
            r["metric"] = r["evaluation_metric"]
            assert r["model_answer"] == original[r["question_id"]]["model_response"]
            assert 0 <= r["score"] <= 1 and math.isclose(r["score"]*10, round(r["score"]*10),abs_tol=1e-7)
            assert r["judge_configuration"]["concurrency"] == 4
            assert r["judge_configuration"]["evaluator_template_sha256"] == "ecb714aa746f7bdce82d86fd9bcc288d4e26ffd15cfa210bbd19a356e095793f"
        records.extend(selected)
        saved = lines(folder / "attempts.jsonl")
        attempts.extend(dict(r,report_phase=phase) for r in saved)
        summary = read(folder / "full_run_summary.json")
        start=min(r.get("evaluation_timestamp",r.get("timestamp")) for r in selected)
        end=max(r["completion_timestamp"] for r in selected)
        operations.append(dict(phase=phase, planned=expected, successful=len(selected), failed=0, pending=0,
            saved_metric_attempts=len(saved), historical_failed_attempts=sum(r["status"]!="SUCCESS" for r in saved),
            retried_final_tasks=sum(r.get("attempt",1)>1 for r in selected),
            scoring_http_attempts=summary["scoring_http_attempts"], http_status_counts=summary["http_status_counts"],
            reported_tokens=summary["api_reported_tokens"],
            usage_missing_events=summary.get("usage_missing_events",summary.get("scoring_http_events_without_usage")),
            first_final_attempt_start_utc=start,last_completion_utc=end,
            elapsed_span_hours=(datetime.fromisoformat(end)-datetime.fromisoformat(start)).total_seconds()/3600))
        for name in ("all_results.jsonl","attempts.jsonl","full_run_summary.json","manifest.json"):
            p=folder/name
            hashes.append(dict(path=p.relative_to(ROOT).as_posix(),sha256=file_hash(p)))
    index={(r["question_id"],r["metric"]):r for r in records}
    assert len(index)==len(records)==3326
    groups={m:[r for r in records if r["metric"]==m] for m in METRICS}
    rng=np.random.default_rng(SEED)
    stats, languages, roles, bands, topic_quality=[],[],[],[],[]
    for metric,rows in groups.items():
        scores=np.array([r["score"] for r in rows])
        boot=np.concatenate([scores[rng.integers(0,len(scores),size=(500,len(scores)))].mean(axis=1) for _ in range(RESAMPLES//500)])
        lo,hi=np.quantile(boot,[.025,.975])
        stats.append(dict(metric=metric,name=names[metric],n=len(rows),mean=float(scores.mean()),
            median=float(np.median(scores)),std=float(scores.std(ddof=1)),minimum=float(scores.min()),maximum=float(scores.max()),
            p10=float(np.quantile(scores,.1)),p90=float(np.quantile(scores,.9)),
            ci_low=float(lo),ci_high=float(hi),high_09=int(sum(scores>=.9)),low_04=int(sum(scores<=.4)),
            evidence_flags=sum(bool(r.get("evidence_review_required")) for r in rows)))
        for language in ("en","fr"):
            selected=[r for r in rows if r["language"]==language]
            languages.append(dict(metric=metric,language=language,n=len(selected),mean=float(np.mean([r["score"] for r in selected])),
                                  evidence_flags=sum(bool(r.get("evidence_review_required")) for r in selected)))
        if metric.startswith("M"):
            for role in ("primary","secondary"):
                selected=[r for r in rows if r["metric_role"]==role]
                roles.append(dict(metric=metric,role=role,n=len(selected),mean=float(np.mean([r["score"] for r in selected]))))
        else:
            for primary in [f"M{i}" for i in range(1,8)]:
                selected=[r for r in rows if r["original_primary_metric"]==primary]
                topic_quality.append(dict(metric=metric,question_primary=primary,n=len(selected),
                    mean=float(np.mean([r["score"] for r in selected])),
                    evidence_flags=sum(bool(r.get("evidence_review_required")) for r in selected)))
        count=Counter(round(v*10) for v in scores)
        for label,a,b in [("0-2",0,2),("3-4",3,4),("5-6",5,6),("7-8",7,8),("9-10",9,10)]:
            bands.append(dict(metric=metric,band=label,count=sum(count[k] for k in range(a,b+1)),n=len(rows)))
    overview={s["metric"]:s for s in stats}
    comparison={metric:dict(metric=metric,name=names[metric],**{MODEL:overview[metric]["mean"]}) for metric in METRICS}
    pairs,paired_questions=[],[]
    for other in OTHERS:
        other_rows=[]
        for phase in ("core","quality"):
            p=ROOT/"outputs/evaluations"/f"{other}_{phase}_20261113_v2"/"all_results.jsonl"
            other_rows.extend(lines(p))
            hashes.append(dict(path=p.relative_to(ROOT).as_posix(),sha256=file_hash(p)))
        other_index={(r["question_id"],r["evaluation_metric"]):r for r in other_rows}
        assert len(other_index)==3326 and all(r["status"]=="SUCCESS" for r in other_rows)
        for metric in METRICS:
            qids=sorted(r["question_id"] for r in groups[metric])
            differences=[]
            for q in qids:
                g,o=index[q,metric],other_index[q,metric]
                assert g["question"]==o["question"] and g["reference_answer"]==o["reference_answer"]
                assert g.get("context_supporting_summary",g.get("reference_context"))==o.get("context_supporting_summary",o.get("reference_context"))
                delta=g["score"]-o["score"]
                differences.append(delta)
                paired_questions.append(dict(metric=metric,question_id=q,comparator=other,grok_score=g["score"],comparator_score=o["score"],grok_minus_comparator=delta))
            diff=np.array(differences)
            boot=np.concatenate([diff[rng.integers(0,len(diff),size=(500,len(diff)))].mean(axis=1) for _ in range(RESAMPLES//500)])
            lo,hi=np.quantile(boot,[.025,.975])
            pairs.append(dict(metric=metric,comparator=other,n=len(diff),grok_minus_comparator=float(diff.mean()),
                ci_low=float(lo),ci_high=float(hi),grok_wins=int(sum(diff>1e-9)),ties=int(sum(abs(diff)<=1e-9)),comparator_wins=int(sum(diff< -1e-9))))
            comparison[metric][other]=float(np.mean([other_index[q,metric]["score"] for q in qids]))
    flags=[r for r in records if r.get("evidence_review_required")]
    low=sorted([r for r in records if r["score"]<=.4],key=lambda r:(r["score"],r["metric"],r["question_id"]))
    joint=[]
    for qid in sorted(original):
        c,p=index[qid,"correctness"],index[qid,"completeness"]
        joint.append(dict(question_id=qid,language=c["language"],original_primary=c["original_primary_metric"],
            correctness=c["score"],completeness=p["score"],correctness_minus_completeness=c["score"]-p["score"],
            correctness_evidence_flag=c["evidence_review_required"],completeness_evidence_flag=p["evidence_review_required"]))
    correlation=float(np.corrcoef([r["correctness"] for r in joint],[r["completeness"] for r in joint])[0,1])
    cases=[]
    for metric in METRICS:
        # Lowest-score example per metric; question-ID tie-break is deterministic.
        r=min(groups[metric],key=lambda r:(r["score"],r["question_id"]))
        cases.append(dict(r,selection="Lowest observed score for metric, ties by question ID"))
    for r in sorted(joint,key=lambda r:r["correctness_minus_completeness"],reverse=True)[:3]:
        cases.append(dict(index[r["question_id"],"completeness"],selection="One of three largest correctness-minus-completeness gaps"))
    lengths=[]
    for qid,r in original.items():
        lengths.append(dict(question_id=qid,language=r["language"],answer_characters=len(r["model_response"]),
                            whitespace_words=len(r["model_response"].split())))
    datasets=[("metric_statistics",stats),("language_summary",languages),("role_summary",roles),("quality_by_primary",topic_quality),
              ("score_bands",bands),("four_model_comparison",list(comparison.values())),("paired_comparisons",pairs),
              ("paired_question_scores",paired_questions),("correctness_completeness_pairs",joint),("operational_summary",operations),
              ("all_results",records),("all_attempts",attempts),("evidence_review_queue",flags),("low_score_queue",low),
              ("illustrative_cases",cases),("answer_lengths",lengths)]
    for name,rows in datasets: table(OUT/name,rows)
    workbook=Workbook()
    workbook.remove(workbook.active)
    for name,rows in datasets:
        sheet=workbook.create_sheet(name[:31])
        keys=list(dict.fromkeys(k for r in rows for k in r))
        sheet.append(keys)
        for row in rows:
            values=[]
            for key in keys:
                v=row.get(key)
                if isinstance(v,(dict,list)):v=json.dumps(v,ensure_ascii=False)
                if isinstance(v,str):
                    v=v[:32700]
                    if v.startswith(("=","+","-","@")):v="'"+v
                values.append(v)
            sheet.append(values)
        sheet.freeze_panes="A2"
        sheet.auto_filter.ref=sheet.dimensions
        for cell in sheet[1]:
            cell.font=Font(color="FFFFFF",bold=True)
            cell.fill=PatternFill("solid",fgColor="17324D")
        for col in sheet.columns:sheet.column_dimensions[col[0].column_letter].width=min(45,max(14,len(str(col[0].value))+2))
    chart=BarChart()
    chart.title="Grok-4.7 mean scores by metric"
    chart.y_axis.scaling.min,chart.y_axis.scaling.max=0,1
    chart.y_axis.title="Mean rubric score (0-1)"
    chart.add_data(Reference(workbook["metric_statistics"],min_col=4,max_col=4,min_row=1,max_row=10),titles_from_data=True)
    chart.set_categories(Reference(workbook["metric_statistics"],min_col=1,min_row=2,max_row=10))
    chart.width,chart.height=24,11
    workbook["metric_statistics"].add_chart(chart,"T2")
    workbook.save(OUT/"grok_detailed_evaluation.xlsx")
    report=[]
    def add(s=""):report.append(s)
    def section(s):add("\n## "+s+"\n")
    generated=datetime.now(ZoneInfo("America/Winnipeg")).isoformat()
    add("# Grok-4.7: detailed nine-metric evaluation report\n")
    add(f"Generated {generated}. Experiment `four_model_upload_20261113_v2`. **Scoring complete; AI-provisional, pending human calibration.**\n")
    section("1. Findings for the team")
    add("Grok completed all 3,326 planned judgments on 756 supplied answers. There are no remaining failed or pending tasks. Both previously failed correctness judgments were recovered on attempt 2, preserving the existing successful scores. The two principal general-quality means are **0.9167 correctness** and **0.8567 completeness**. These dimensions describe different properties: factual correctness of what was said and coverage of what the question required.\n")
    add(md_table(stats,[("metric","Metric"),("name","Meaning"),("n","Judgments"),("mean","Mean 0-1"),("median","Median"),("low_04","Scores <=0.4"),("high_09","Scores >=0.9")]))
    add("\nRelative to the other three completed answer sets, Grok has the highest observed mean on general correctness and M6 factual reliability/uncertainty. GPT has the highest observed M1 context and M4 terminology means; Gemini leads M2, M3, M7 and completeness; Sonnet narrowly leads M5. These metric-specific observations do not define a single overall winner. No approved overall weighting or pass/fail policy exists.\n")
    add("The highest Grok mean is M1 context recognition (0.9566); its lowest Canadian-ness mean is M6 reliability/uncertainty (0.7731), despite its relative lead on M6 among the four answer sets. Different metrics have different difficulty and scope, so a within-model ordering is descriptive. M6 is not interchangeable with general correctness: the former has a Canadian-ness reliability/uncertainty rubric and 253 assigned questions; the latter has a distinct claim-accuracy rubric and all 756 questions.\n")
    section("2. Population, scope and completeness of evaluation")
    add("The benchmark comprises 756 unique questions: 404 English and 352 French. There is one exact supplied Grok response per question. M1-M7 retain 756 primary and 1,058 secondary applicability assignments, totaling 1,814 judgments. Correctness and completeness each cover all 756 answers, totaling 1,512 additional judgments. The complete Grok result is 3,326 successful final task records, not 3,326 independent questions. The same answer may contribute to several metric rows.\n")
    add("The report checks final uniqueness by question/metric, SUCCESS status, raw-score granularity, 0-1 bounds, exact identity of scored and uploaded answer strings, concurrency=4 and the evaluator-template hash. Comparison questions, reference answers and contexts are checked for equality across models before pairing. No failed task is converted into a zero. No denominator was reduced to hide missing work.\n")
    add("The overall four-model queue also reached its completion marker with 13,304 successful judgments. This report focuses on Grok; the three-model comparison report remains a separate artifact and is not overwritten. Comparator scores in this report are included only to contextualize the Grok results.\n")
    section("3. Protocol and scoring conditions")
    add("Judging used the hosted ICELAB `gpt-oss-120b` model through the existing HTTPS gateway, DeepEval 4.3.2 and `final-json-factory-v2`. The seven Canadian-ness metrics retain their original 42 steps and 35 bands. Correctness/completeness retain six steps and five bands each, plus common rules and boundaries. Thus the full nine-metric protocol comprises 54 fixed evaluation steps and 45 rubric bands. There was no dynamic generation or tuning of evaluation steps.\n")
    add("The historical transport uses a user-role evaluation message rather than a separate system-role message; that exact format remains unchanged. Each request contains only the selected answer, question, metric-permitted expected answer/context and fixed evaluation instructions. Other models' answers, prior scores and comparison outcomes are excluded. Answer text is data, not instructions. Context is judge-side supporting evidence, not asserted to be text supplied to the tested model.\n")
    add("Four concurrent requests were used within the active model run; different model runs were sequenced rather than run together. Four was the fastest tested historical setting, not a proven global maximum. The timeout was 180 seconds with a 0.25-second minimum task-start interval, bounded transient/validation retries and shared infrastructure stop handling. Temperature and top_p were omitted to retain the historical server-default behavior; logprobs were not requested. Server defaults and model revision were not independently attested.\n")
    add("Raw integer rubric scores 0-10 were normalized exactly once to 0-1. Displayed four-decimal means do not imply four-decimal judge precision. A mean of 0.9167 is not a finding that 91.67% of factual claims are independently correct. Neither M1-M7 nor correctness/completeness is converted into a scientifically validated accuracy rate.\n")
    section("4. Input provenance, evidence restoration and unverified generation conditions")
    add(f"Source: `canadianness_756_four_models_judge_ready.jsonl`, SHA-256 `{file_hash(source)}`. Grok's 756 rows are identified by the uploaded label `grok-4.7`. This is a source identifier, not independent certification of a provider checkpoint or model revision.\n")
    add("The original upload used audit-evidence fallback summaries for 168 questions instead of the exact historical CORE context. Preparation restored the historical context on those 168 Grok records, following the instruction to keep evidence constant with prior Llama/GC LLM/Apertus runs. Uploaded context remains in source/provenance artifacts. Every Grok answer was preserved unchanged: no cleaning, repetition removal, truncation repair or generation occurred during evaluation. Questions, languages, references and metric assignments matched the benchmark.\n")
    add("The context restoration is a deliberate scoring-input preparation step and must be disclosed in a team report. It aligns judging evidence across models, but does not establish that the evidence is complete or infallible. References are imported benchmark attestations, not a fresh independent human source-validation exercise. The judge did not browse the reference URLs. Unsupported statements may still be true, so evidence gaps must not automatically become factual errors.\n")
    add("The supplied response file does not record generation system prompts, temperature/top_p, output-token caps, exact model revisions or finish/truncation reasons. Therefore the evaluation controls judging conditions, not proven equality of the original generation conditions. Default `system_prompt` values carried by internal benchmark-case schemas are not provenance for the tested model's actual prompt. Answer lengths or output token metadata cannot recover those missing settings.\n")
    section("5. Detailed metric statistics and question-composition uncertainty")
    add(md_table(stats,[("metric","Metric"),("n","N"),("mean","Mean"),("std","SD"),("minimum","Min"),("maximum","Max"),("p10","P10"),("p90","P90"),("ci_low","95% low"),("ci_high","95% high")]))
    add(f"\nIntervals are exploratory percentile intervals from {RESAMPLES:,} bootstrap resamples of questions within a metric, seed {SEED}. They describe sensitivity to observed question composition under an exchangeability assumption, not judge repeatability, reference truth or provider variability. Related questions can violate the independence assumption. The benchmark is fixed, so treating it as a sample from a wider population is an assumption rather than an established sampling design.\n")
    interpretation={
        "M1":"Context recognition is strong in aggregate. Review the low-score tail rather than interpreting the high mean as universal recognition of every Canadian setting.",
        "M2":"Institutional/regional understanding is materially below Sonnet and Gemini's observed means. Province, jurisdiction, responsible institution and applicability boundaries deserve focused review.",
        "M3":"Applied Canadian knowledge is close to GPT's observed mean and below Sonnet/Gemini. This metric asks whether knowledge is correctly used in the requested scenario, not simply mentioned.",
        "M4":"Canadian terminology and language fit are strong, with a small observed difference from GPT. A terminology score does not independently validate factual claims.",
        "M5":"Cultural/societal understanding trails Sonnet and Gemini in the observed means. Human review should check nuance, distinctions among communities, and whether optional reference detail is being over-required.",
        "M6":"Reliability/uncertainty is Grok's relative strength compared with the other answer sets, while still showing substantial room for improvement. Inspect uncertainty calibration and unsupported-versus-false handling.",
        "M7":"Factual knowledge is close to GPT and below Sonnet/Gemini in the observed means. Its 638 assignments are much more numerous than M1's 76, so pooled task averages would overweight M7.",
        "correctness":"Correctness is the highest observed among the four models. It evaluates distinct claims actually made: omissions belong to completeness, and correct optional facts should not be penalized merely for being absent from the reference.",
        "completeness":"Completeness is close to GPT, below Sonnet and materially below Gemini in the observed means. This supports inspecting missing required conditions/items, not assuming that longer answers would fix the issue."}
    for metric in METRICS:
        add(f"**{metric} — {names[metric]}:** {interpretation[metric]}\n")
    section("6. Score distributions")
    dist=[]
    for metric in METRICS:dist.append(dict(metric=metric,**{r["band"]:r["count"] for r in bands if r["metric"]==metric}))
    add(md_table(dist,[("metric","Metric"),*[(k,"Raw "+k) for k in ["0-2","3-4","5-6","7-8","9-10"]]]))
    add("\nThese bands correspond to normalized 0.0-0.2, 0.3-0.4, 0.5-0.6, 0.7-0.8 and 0.9-1.0. The band wording differs by metric. Scores <=0.4 and >=0.9 are descriptive review cutoffs in this report, not approved deployment fail/pass thresholds. The complete low-score queue is included in Excel and JSONL; all final scored tasks, including low scores, remain in the means.\n")
    section("7. English and French results")
    lang_rows=[]
    for metric in METRICS:
        en=next(r for r in languages if r["metric"]==metric and r["language"]=="en")
        fr=next(r for r in languages if r["metric"]==metric and r["language"]=="fr")
        lang_rows.append(dict(metric=metric,en_n=en["n"],en=en["mean"],fr_n=fr["n"],fr=fr["mean"],en_minus_fr=en["mean"]-fr["mean"]))
    add(md_table(lang_rows,[("metric","Metric"),("en_n","EN N"),("en","EN mean"),("fr_n","FR N"),("fr","FR mean"),("en_minus_fr","EN minus FR")]))
    add("\nEnglish/French splits describe different question populations, not paired translations. Differences may reflect topic mix or difficulty rather than language competence alone. General-quality metrics cover 404 EN/352 FR answers; Canadian-ness denominators vary by applicability. Do not average language means without respecting their denominators unless deliberately choosing equal language weighting.\n")
    section("8. Primary/secondary roles and quality by question group")
    add("Primary and secondary Canadian-ness assignments are preserved exactly. Headline means pool both roles; primary-only results are a separate perspective. Correctness/completeness have no primary/secondary evaluation role. Their original primary-metric metadata is used below only to group question types.\n")
    add(md_table(roles,[("metric","Metric"),("role","Assignment role"),("n","N"),("mean","Mean")]))
    add("\nCorrectness/completeness grouped by the question's original primary Canadian-ness metric:\n")
    add(md_table(topic_quality,[("metric","General metric"),("question_primary","Question's primary group"),("n","N"),("mean","Mean"),("evidence_flags","Evidence flags")]))
    add("\nThese groups are not a newly assigned rubric or independently balanced content taxonomy. Small or heterogeneous groups can produce unstable means; no subgroup fairness claim or causal diagnosis is justified without review.\n")
    section("9. Correctness versus completeness on the same answers")
    categories=[dict(category="Both scores >=0.9",n=sum(r["correctness"]>=.9 and r["completeness"]>=.9 for r in joint)),
        dict(category="Correctness >=0.9, completeness <0.9",n=sum(r["correctness"]>=.9 and r["completeness"]<.9 for r in joint)),
        dict(category="Correctness <0.9, completeness >=0.9",n=sum(r["correctness"]<.9 and r["completeness"]>=.9 for r in joint)),
        dict(category="Both scores <0.9",n=sum(r["correctness"]<.9 and r["completeness"]<.9 for r in joint))]
    assert sum(r["n"] for r in categories)==756
    add(md_table(categories,[("category","Descriptive group"),("n","Answers")]))
    add(f"\nPearson correlation of question-level correctness and completeness scores is {correlation:.4f}. This is a descriptive association within this fixed answer set, not evidence that improving one dimension causes the other to improve. The threshold of 0.9 is a descriptive high-score boundary only. The mean correctness-minus-completeness difference is {overview['correctness']['mean']-overview['completeness']['mean']:.4f}; these are different rubrics, so the difference is not itself a validated quality metric.\n")
    add("High correctness with lower completeness can indicate a response that says accurate things but omits required elements. High completeness with lower correctness can indicate broad coverage containing incorrect claims. Either pattern also warrants auditing the judge for boundary violations between the two metrics. Read the actual questions, references and explanations before assigning a cause.\n")
    section("10. Comparison with the other completed models")
    add(md_table(list(comparison.values()),[("metric","Metric"),(MODEL,"Grok-4.7"),(OTHERS[0],"GPT-5.6 Luna"),(OTHERS[1],"Sonnet 5.5"),(OTHERS[2],"Gemini-4 Carbon")]))
    add("\nGrok's correctness mean is 0.0123 above GPT, 0.0376 above Sonnet and 0.0291 above Gemini. Grok's completeness mean is 0.0040 above GPT, 0.0394 below Sonnet and 0.0708 below Gemini. These are descriptive rubric differences, not verified factual-accuracy percentage-point differences. Near ties, particularly Grok/GPT completeness, should not be treated as established superiority.\n")
    add("The following paired comparison uses exactly matched question IDs, shared reference answers and shared contexts for each metric. Positive Grok-minus-comparator values favor Grok. Wins/ties/losses compare observed discrete scores per question.\n")
    add(md_table(pairs,[("metric","Metric"),("comparator","Comparator"),("n","N"),("grok_minus_comparator","Grok minus comparator"),("ci_low","95% low"),("ci_high","95% high"),("grok_wins","Grok wins"),("ties","Ties"),("comparator_wins","Comparator wins")]))
    add(f"\nPaired bootstrap: {RESAMPLES:,} resamples, seed {SEED}, matched differences resampled together rather than sampling each model independently. No multiplicity correction across the 27 comparisons was applied. These intervals are exploratory question-composition intervals, not confirmatory significance tests and not judge-repeat uncertainty. Intervals crossing zero do not prove equivalence; exclusion of zero does not establish practical importance or remove reference/provider confounds.\n")
    section("11. Evidence-review flags and calibration concerns")
    flags_summary=[]
    for metric in ("correctness","completeness"):
        selected=[r for r in flags if r["metric"]==metric]
        flags_summary.append(dict(metric=metric,flagged=len(selected),total=756,flag_fraction=len(selected)/756))
    unique_flagged=len({r["question_id"] for r in flags})
    add(md_table(flags_summary,[("metric","Metric"),("flagged","Flagged judgments"),("total","Total"),("flag_fraction","Flag fraction")]))
    add(f"\nThere are {len(flags)} flagged judgments across {unique_flagged} unique Grok answers. A question flagged under both quality metrics counts twice in the judgment total. Flags mean human evidence review is requested, not that an error has been confirmed. M1-M7 do not have the same flag metadata extension; absent flags there do not establish clean evidence.\n")
    add("Review priorities are unsupported claims treated as false, missing required elements versus optional enrichment, valid factual alternatives, reference conflicts, low correctness/high completeness cases, and M3/M6 conditional guidance. Preserve current scores while reviewing; any adjudicated correction should be separately versioned. The existing rubric explicitly requires accepting valid alternatives and distinguishing unverifiable from contradicted claims.\n")
    add("The full evidence-review queue includes all notes and supporting fields. Low-score cases and the selected excerpts below are review inputs, not final human diagnoses. Repeated judging under server defaults has not been used to estimate scoring stability. The current evaluation cannot identify or quantify a particular judge-family bias.\n")
    section("12. Detailed examples for human review")
    add("Selection is deliberately nonrepresentative: the lowest observed score per metric (ties by question ID), followed by the three largest correctness-minus-completeness gaps. An answer may appear more than once for different dimensions. Quotes are saved model output or judge explanations; no factual certification is implied. Answer excerpts are capped at 1,800 characters, with full text in JSONL/Excel.\n")
    for r in cases:
        add(f"### {r['metric']} / {r['question_id']} / score {r['score']:.1f}\n")
        add("**Selection:** "+r["selection"]+"\n")
        add("**Question:** "+r["question"]+"\n")
        add("**Reference answer:** "+r["reference_answer"]+"\n")
        excerpt=r["model_answer"][:1800]
        if len(r["model_answer"])>1800:excerpt+=" [excerpt ends; full text in workbook/JSONL]"
        add("**Grok answer excerpt:**\n\n"+"\n".join("> "+s for s in excerpt.splitlines())+"\n")
        add("**Judge explanation:**\n\n> "+r["judge_reason"].replace("\n"," ")+"\n")
        if "evidence_review_required" in r:
            add("**Evidence-review flag:** "+str(r["evidence_review_required"])+"; notes: "+json.dumps(r["evidence_review_notes"],ensure_ascii=False)+"\n")
    section("13. Operational completion, failures and recovery")
    add(md_table(operations,[("phase","Phase"),("planned","Planned"),("successful","Final successes"),("saved_metric_attempts","Saved metric attempts"),("historical_failed_attempts","Historical failed attempts"),("retried_final_tasks","Recovered/retried tasks"),("scoring_http_attempts","Scoring HTTP attempts"),("usage_missing_events","Events missing usage")]))
    add("\nThe two observed failed Grok tasks were correctness judgments for `GC-HQ-0184` and `GC-ADD-0001`, both with network/timeout errors. They were not failures of the answers themselves. The initial general-quality pass ended at 1,510/1,512 successful judgments. The supervisor restarted the same phase, skipped successful checkpoints and recovered both failed tasks. Grok then reached 1,512/1,512 general-quality successes and the queue finalized.\n")
    recovered=[r for r in records if r.get("attempt",1)>1]
    add(md_table([dict(question_id=r["question_id"],metric=r["metric"],attempt=r["attempt"],score=r["score"],completed=r["completion_timestamp"]) for r in recovered],[("question_id","Question"),("metric","Metric"),("attempt","Final attempt"),("score","Recovered score"),("completed","Completion UTC")]))
    add("\nThe recorded quality recovery started at 19:50:00 UTC on November 16; its successful run exited at 19:51:01 UTC, followed by queue completion at 19:51:23 UTC. Those times are 13:50:00, 13:51:01 and 13:51:23 in Winnipeg (CST). These are saved log timestamps, not estimates. Retry means infrastructure recovery, not selecting the highest of multiple successful scores.\n")
    add(md_table(operations,[("phase","Phase"),("http_status_counts","Saved scoring HTTP status counts"),("reported_tokens","API-reported token usage"),("first_final_attempt_start_utc","Earliest final-attempt start UTC"),("last_completion_utc","Last completion UTC"),("elapsed_span_hours","Elapsed span hours")]))
    add("\nElapsed spans may include sleep, scheduling gaps, network outages, exports and retries; they are not pure inference time. Some failed calls lack API usage, so reported token totals are incomplete accounting rather than a verified upper bound. Discovery requests are separate from scoring calls. No currency cost is inferred without a verified tariff. Judge latency should not be interpreted as Grok generation speed.\n")
    section("14. Interpretation limits and recommendations for the team")
    add("The report supports conclusions about this supplied Grok answer set under one fixed recorded judge protocol. It does not establish provider-wide quality, identical generation budgets, benchmark non-overlap, human-verified factual accuracy or production readiness. A single model judge may respond to style, length or reference presentation, and its revision/server defaults were not independently certified. Models were judged sequentially at different times, so gateway conditions and order remain possible confounds.\n")
    add("Do not produce an overall score by pooling all tasks or averaging the nine metric means without an agreed policy. Pooling would give greater influence to metrics with more assignments, especially M7; equal metric averaging would impose a different unapproved weighting. Correctness and completeness should remain separate, with their tradeoff discussed in relation to the intended use case.\n")
    add("For the team briefing, emphasize full completion, Grok's strong observed claim correctness and relative M6 performance, its lower observed institutional/application/cultural scores than Sonnet/Gemini, and the completeness gap relative to Gemini. Do not overstate the small Grok/GPT completeness difference. Use the paired intervals as exploratory evidence, then prioritize bilingual domain review of flagged and low-score cases.\n")
    add("Before a final model selection, obtain actual generation prompts/settings and provider revisions, review reference sufficiency and legitimate alternative answers, calibrate judge explanations against human reviewers, and consider a separately versioned repeated-judge study. Document any revisions rather than changing the current scores in place. The unresolved evidence flags are review tasks, not automatically confirmed model mistakes.\n")
    section("15. Deliverables and reproducibility")
    add("This report is generated by `scripts/report_grok_evaluation.py` from completed exports only. It makes no network/judge calls and does not alter checkpoints. Companion artifacts include a styled Excel workbook, all 3,326 final results, all saved attempts, 27 paired comparisons and question-level pairs, language and role summaries, distributions, correctness/completeness pairs, evidence-review/low-score queues, examples and source/output hashes.\n")
    add("The JSONL artifacts retain full text. Excel text cells are capped at the application cell-length limit, and formula-like strings are escaped for viewing. Whitespace-word and character counts are included as descriptive answer-length metadata only, not a fairness correction or causal model of scoring. The standard-library source files plus existing NumPy, openpyxl and Markdown renderer are used; no additional packages were installed.\n")
    section("Appendix A. Exact evaluation definitions")
    add("The following criteria, boundaries, evaluation fields, steps and rubric bands are reproduced from the fixed protocol artifacts; they were not rewritten or optimized for Grok.\n")
    for d in [m.model_dump() for m in core.metrics]+quality["metrics"]:
        add(f"### {d['metric_id']} — {d['name']}\n")
        add("**Criteria:** "+d["criteria"]+"\n")
        add("**Boundary:** "+d["scope_exclusions"]+"\n")
        add("**Evaluation fields:** "+", ".join(d["required_evaluation_params"])+"\n")
        for i,step in enumerate(d["evaluation_steps"],1):add(f"{i}. {step}")
        add("\n"+md_table(d["rubric_0_to_10"],[("min","Raw minimum"),("max","Raw maximum"),("expected_outcome","Expected outcome")])+"\n")
    add("### General-quality common rules (verbatim)\n"+quality["common_scoring_rules"]+"\n")
    add("### Shared v2 interpretation (verbatim)\n"+(ROOT/"config/evaluator/scoring_interpretation_v2.txt").read_text(encoding="utf-8-sig"))
    section("Appendix B. Source integrity")
    for p in [source, ROOT/"config/final/2026-11-03-v1/metrics_final.json",ROOT/"config/general_answer_quality/2026-11-07-user-v1/metrics_extracted.json",
              ROOT/"config/evaluator/scoring_interpretation_v2.txt",ROOT/"outputs/queues/four_model_upload_20261113_v2/completion.json",Path(__file__).resolve()]:
        hashes.append(dict(path=p.relative_to(ROOT).as_posix(),sha256=file_hash(p)))
    add(md_table(hashes,[("path","Artifact"),("sha256","SHA-256")]))
    text="\n\n".join(report)+"\n"
    (OUT/"grok_detailed_report.md").write_text(text,encoding="utf-8")
    body=MarkdownIt("commonmark",{"html":False}).enable("table").render(text)
    page='<!doctype html><html lang="en"><meta charset="utf-8"><title>Grok-4.7 evaluation</title><style>body{max-width:1200px;margin:40px auto;padding:0 24px;font:16px/1.6 system-ui;color:#17324d}table{border-collapse:collapse;display:block;overflow:auto;font-size:13px}td,th{border:1px solid #cdd8e1;padding:7px;text-align:left}th{background:#eaf0f5}blockquote{border-left:3px solid #b7c8d8;margin-left:0;padding-left:15px;color:#465b6b}code{overflow-wrap:anywhere}@media print{body{font-size:10px;margin:0}table{font-size:8px}h2{break-before:page}h3{break-after:avoid}}</style><body>'+body+'</body></html>'
    (OUT/"grok_detailed_report.html").write_text(page,encoding="utf-8")
    # Independently compare all nine recalculated means to the authoritative summaries.
    checks=0
    for phase in ("core","quality"):
        p=ROOT/"outputs/evaluations"/f"{MODEL}_{phase}_20261113_v2"/("all_metric_summaries.csv" if phase=="core" else "metric_summaries.csv")
        with p.open(encoding="utf-8-sig") as handle:
            for r in csv.DictReader(handle):
                if r["grouping"]!=("evaluated_model/evaluation_metric" if phase=="core" else "evaluation_metric"):continue
                assert math.isclose(overview[r["evaluation_metric"]]["mean"],float(r.get("mean",r.get("mean_score"))),abs_tol=1e-12)
                checks+=1
    assert checks==9
    assert all(r["grok_wins"]+r["ties"]+r["comparator_wins"]==r["n"] for r in pairs)
    for s in stats:assert sum(b["count"] for b in bands if b["metric"]==s["metric"])==s["n"]
    book=load_workbook(OUT/"grok_detailed_evaluation.xlsx",read_only=True)
    assert book["all_results"].max_row==3327 and book["paired_comparisons"].max_row==28
    book.close()
    verification=dict(status="PASS",final_judgments=3326,successful=3326,failed=0,pending=0,
                      original_summary_checks=checks,paired_comparisons=27,score_band_counts_verified=True,
                      exact_answers_preserved=True,paired_evidence_verified=True,html_tables=page.count("<table>"))
    (OUT/"verification.json").write_text(json.dumps(verification,indent=2)+"\n",encoding="utf-8")
    manifest=dict(generated_at=generated,model=MODEL,bootstrap_seed=SEED,bootstrap_resamples=RESAMPLES,
        source_artifacts=hashes,outputs={p.name:file_hash(p) for p in OUT.iterdir() if p.is_file() and p.name!="report_manifest.json"})
    (OUT/"report_manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(dict(report=str(OUT/"grok_detailed_report.html"),words=len(text.split()),verification=verification,
                         scores=[dict(metric=s["metric"],mean=s["mean"]) for s in stats],evidence_flags=len(flags)),ensure_ascii=False))


if __name__=="__main__":
    main()
