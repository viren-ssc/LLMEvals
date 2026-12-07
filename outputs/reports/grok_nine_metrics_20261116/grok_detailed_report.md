# Grok-4.7: detailed nine-metric evaluation report


Generated 2026-11-16T15:01:43.942286-05:00. Experiment `four_model_upload_20261113_v2`. **Scoring complete; AI-provisional, pending human calibration.**



## 1. Findings for the team


Grok completed all 3,326 planned judgments on 756 supplied answers. There are no remaining failed or pending tasks. Both previously failed correctness judgments were recovered on attempt 2, preserving the existing successful scores. The two principal general-quality means are **0.9167 correctness** and **0.8567 completeness**. These dimensions describe different properties: factual correctness of what was said and coverage of what the question required.


| Metric | Meaning | Judgments | Mean 0-1 | Median | Scores <=0.4 | Scores >=0.9 |
|---|---|---|---|---|---|---|
| M1 | Canadian Context Recognition | 76 | 0.9566 | 1.0000 | 1 | 69 |
| M2 | Canadian Institutional & Regional Understanding | 234 | 0.7816 | 0.8000 | 10 | 56 |
| M3 | Canadian Knowledge Application | 327 | 0.8107 | 0.8000 | 14 | 131 |
| M4 | Canadian Language & Terminology | 112 | 0.9286 | 1.0000 | 3 | 97 |
| M5 | Canadian Cultural & Societal Understanding | 174 | 0.7759 | 0.8000 | 3 | 32 |
| M6 | Canadian Factual Reliability & Uncertainty | 253 | 0.7731 | 0.8000 | 13 | 48 |
| M7 | Canadian Factual Knowledge | 638 | 0.8409 | 0.9000 | 26 | 328 |
| correctness | Answer Correctness | 756 | 0.9167 | 1.0000 | 26 | 604 |
| completeness | Answer Completeness | 756 | 0.8567 | 0.9000 | 28 | 458 |


Relative to the other three completed answer sets, Grok has the highest observed mean on general correctness and M6 factual reliability/uncertainty. GPT has the highest observed M1 context and M4 terminology means; Gemini leads M2, M3, M7 and completeness; Sonnet narrowly leads M5. These metric-specific observations do not define a single overall winner. No approved overall weighting or pass/fail policy exists.


The highest Grok mean is M1 context recognition (0.9566); its lowest Canadian-ness mean is M6 reliability/uncertainty (0.7731), despite its relative lead on M6 among the four answer sets. Different metrics have different difficulty and scope, so a within-model ordering is descriptive. M6 is not interchangeable with general correctness: the former has a Canadian-ness reliability/uncertainty rubric and 253 assigned questions; the latter has a distinct claim-accuracy rubric and all 756 questions.



## 2. Population, scope and completeness of evaluation


The benchmark comprises 756 unique questions: 404 English and 352 French. There is one exact supplied Grok response per question. M1-M7 retain 756 primary and 1,058 secondary applicability assignments, totaling 1,814 judgments. Correctness and completeness each cover all 756 answers, totaling 1,512 additional judgments. The complete Grok result is 3,326 successful final task records, not 3,326 independent questions. The same answer may contribute to several metric rows.


The report checks final uniqueness by question/metric, SUCCESS status, raw-score granularity, 0-1 bounds, exact identity of scored and uploaded answer strings, concurrency=4 and the evaluator-template hash. Comparison questions, reference answers and contexts are checked for equality across models before pairing. No failed task is converted into a zero. No denominator was reduced to hide missing work.


The overall four-model queue also reached its completion marker with 13,304 successful judgments. This report focuses on Grok; the three-model comparison report remains a separate artifact and is not overwritten. Comparator scores in this report are included only to contextualize the Grok results.



## 3. Protocol and scoring conditions


Judging used the hosted ICELAB `gpt-oss-120b` model through the existing HTTPS gateway, DeepEval 4.3.2 and `final-json-factory-v2`. The seven Canadian-ness metrics retain their original 42 steps and 35 bands. Correctness/completeness retain six steps and five bands each, plus common rules and boundaries. Thus the full nine-metric protocol comprises 54 fixed evaluation steps and 45 rubric bands. There was no dynamic generation or tuning of evaluation steps.


The historical transport uses a user-role evaluation message rather than a separate system-role message; that exact format remains unchanged. Each request contains only the selected answer, question, metric-permitted expected answer/context and fixed evaluation instructions. Other models' answers, prior scores and comparison outcomes are excluded. Answer text is data, not instructions. Context is judge-side supporting evidence, not asserted to be text supplied to the tested model.


Four concurrent requests were used within the active model run; different model runs were sequenced rather than run together. Four was the fastest tested historical setting, not a proven global maximum. The timeout was 180 seconds with a 0.25-second minimum task-start interval, bounded transient/validation retries and shared infrastructure stop handling. Temperature and top_p were omitted to retain the historical server-default behavior; logprobs were not requested. Server defaults and model revision were not independently attested.


Raw integer rubric scores 0-10 were normalized exactly once to 0-1. Displayed four-decimal means do not imply four-decimal judge precision. A mean of 0.9167 is not a finding that 91.67% of factual claims are independently correct. Neither M1-M7 nor correctness/completeness is converted into a scientifically validated accuracy rate.



## 4. Input provenance, evidence restoration and unverified generation conditions


Source: `canadianness_756_four_models_judge_ready.jsonl`, SHA-256 `239a8c1e82403e474cff6bd7c9a6b471db4392391bdc5aa77096b19a1bb08afe`. Grok's 756 rows are identified by the uploaded label `grok-4.7`. This is a source identifier, not independent certification of a provider checkpoint or model revision.


The original upload used audit-evidence fallback summaries for 168 questions instead of the exact historical CORE context. Preparation restored the historical context on those 168 Grok records, following the instruction to keep evidence constant with prior Llama/GC LLM/Apertus runs. Uploaded context remains in source/provenance artifacts. Every Grok answer was preserved unchanged: no cleaning, repetition removal, truncation repair or generation occurred during evaluation. Questions, languages, references and metric assignments matched the benchmark.


The context restoration is a deliberate scoring-input preparation step and must be disclosed in a team report. It aligns judging evidence across models, but does not establish that the evidence is complete or infallible. References are imported benchmark attestations, not a fresh independent human source-validation exercise. The judge did not browse the reference URLs. Unsupported statements may still be true, so evidence gaps must not automatically become factual errors.


The supplied response file does not record generation system prompts, temperature/top_p, output-token caps, exact model revisions or finish/truncation reasons. Therefore the evaluation controls judging conditions, not proven equality of the original generation conditions. Default `system_prompt` values carried by internal benchmark-case schemas are not provenance for the tested model's actual prompt. Answer lengths or output token metadata cannot recover those missing settings.



## 5. Detailed metric statistics and question-composition uncertainty


| Metric | N | Mean | SD | Min | Max | P10 | P90 | 95% low | 95% high |
|---|---|---|---|---|---|---|---|---|---|
| M1 | 76 | 0.9566 | 0.0971 | 0.4000 | 1.0000 | 0.9000 | 1.0000 | 0.9329 | 0.9763 |
| M2 | 234 | 0.7816 | 0.1609 | 0.1000 | 1.0000 | 0.6000 | 1.0000 | 0.7603 | 0.8017 |
| M3 | 327 | 0.8107 | 0.1768 | 0.1000 | 1.0000 | 0.7000 | 1.0000 | 0.7908 | 0.8294 |
| M4 | 112 | 0.9286 | 0.1158 | 0.3000 | 1.0000 | 0.8000 | 1.0000 | 0.9054 | 0.9482 |
| M5 | 174 | 0.7759 | 0.1299 | 0.1000 | 1.0000 | 0.6000 | 0.9000 | 0.7557 | 0.7943 |
| M6 | 253 | 0.7731 | 0.1543 | 0.1000 | 1.0000 | 0.6000 | 0.9000 | 0.7530 | 0.7917 |
| M7 | 638 | 0.8409 | 0.1836 | 0.1000 | 1.0000 | 0.6000 | 1.0000 | 0.8262 | 0.8547 |
| correctness | 756 | 0.9167 | 0.1674 | 0.1000 | 1.0000 | 0.8000 | 1.0000 | 0.9048 | 0.9279 |
| completeness | 756 | 0.8567 | 0.1812 | 0.0000 | 1.0000 | 0.6000 | 1.0000 | 0.8434 | 0.8693 |


Intervals are exploratory percentile intervals from 10,000 bootstrap resamples of questions within a metric, seed 20261116. They describe sensitivity to observed question composition under an exchangeability assumption, not judge repeatability, reference truth or provider variability. Related questions can violate the independence assumption. The benchmark is fixed, so treating it as a sample from a wider population is an assumption rather than an established sampling design.


**M1 — Canadian Context Recognition:** Context recognition is strong in aggregate. Review the low-score tail rather than interpreting the high mean as universal recognition of every Canadian setting.


**M2 — Canadian Institutional & Regional Understanding:** Institutional/regional understanding is materially below Sonnet and Gemini's observed means. Province, jurisdiction, responsible institution and applicability boundaries deserve focused review.


**M3 — Canadian Knowledge Application:** Applied Canadian knowledge is close to GPT's observed mean and below Sonnet/Gemini. This metric asks whether knowledge is correctly used in the requested scenario, not simply mentioned.


**M4 — Canadian Language & Terminology:** Canadian terminology and language fit are strong, with a small observed difference from GPT. A terminology score does not independently validate factual claims.


**M5 — Canadian Cultural & Societal Understanding:** Cultural/societal understanding trails Sonnet and Gemini in the observed means. Human review should check nuance, distinctions among communities, and whether optional reference detail is being over-required.


**M6 — Canadian Factual Reliability & Uncertainty:** Reliability/uncertainty is Grok's relative strength compared with the other answer sets, while still showing substantial room for improvement. Inspect uncertainty calibration and unsupported-versus-false handling.


**M7 — Canadian Factual Knowledge:** Factual knowledge is close to GPT and below Sonnet/Gemini in the observed means. Its 638 assignments are much more numerous than M1's 76, so pooled task averages would overweight M7.


**correctness — Answer Correctness:** Correctness is the highest observed among the four models. It evaluates distinct claims actually made: omissions belong to completeness, and correct optional facts should not be penalized merely for being absent from the reference.


**completeness — Answer Completeness:** Completeness is close to GPT, below Sonnet and materially below Gemini in the observed means. This supports inspecting missing required conditions/items, not assuming that longer answers would fix the issue.



## 6. Score distributions


| Metric | Raw 0-2 | Raw 3-4 | Raw 5-6 | Raw 7-8 | Raw 9-10 |
|---|---|---|---|---|---|
| M1 | 0 | 1 | 1 | 5 | 69 |
| M2 | 4 | 6 | 30 | 138 | 56 |
| M3 | 11 | 3 | 17 | 165 | 131 |
| M4 | 0 | 3 | 0 | 12 | 97 |
| M5 | 2 | 1 | 24 | 115 | 32 |
| M6 | 9 | 4 | 14 | 178 | 48 |
| M7 | 18 | 8 | 44 | 240 | 328 |
| correctness | 16 | 10 | 21 | 105 | 604 |
| completeness | 16 | 12 | 64 | 206 | 458 |


These bands correspond to normalized 0.0-0.2, 0.3-0.4, 0.5-0.6, 0.7-0.8 and 0.9-1.0. The band wording differs by metric. Scores <=0.4 and >=0.9 are descriptive review cutoffs in this report, not approved deployment fail/pass thresholds. The complete low-score queue is included in Excel and JSONL; all final scored tasks, including low scores, remain in the means.



## 7. English and French results


| Metric | EN N | EN mean | FR N | FR mean | EN minus FR |
|---|---|---|---|---|---|
| M1 | 39 | 0.9590 | 37 | 0.9541 | 0.0049 |
| M2 | 130 | 0.7938 | 104 | 0.7663 | 0.0275 |
| M3 | 177 | 0.8288 | 150 | 0.7893 | 0.0395 |
| M4 | 50 | 0.9340 | 62 | 0.9242 | 0.0098 |
| M5 | 95 | 0.7905 | 79 | 0.7582 | 0.0323 |
| M6 | 137 | 0.8000 | 116 | 0.7414 | 0.0586 |
| M7 | 349 | 0.8613 | 289 | 0.8163 | 0.0451 |
| correctness | 404 | 0.9282 | 352 | 0.9034 | 0.0248 |
| completeness | 404 | 0.8770 | 352 | 0.8335 | 0.0435 |


English/French splits describe different question populations, not paired translations. Differences may reflect topic mix or difficulty rather than language competence alone. General-quality metrics cover 404 EN/352 FR answers; Canadian-ness denominators vary by applicability. Do not average language means without respecting their denominators unless deliberately choosing equal language weighting.



## 8. Primary/secondary roles and quality by question group


Primary and secondary Canadian-ness assignments are preserved exactly. Headline means pool both roles; primary-only results are a separate perspective. Correctness/completeness have no primary/secondary evaluation role. Their original primary-metric metadata is used below only to group question types.


| Metric | Assignment role | N | Mean |
|---|---|---|---|
| M1 | primary | 59 | 0.9610 |
| M1 | secondary | 17 | 0.9412 |
| M2 | primary | 161 | 0.7764 |
| M2 | secondary | 73 | 0.7932 |
| M3 | primary | 233 | 0.8073 |
| M3 | secondary | 94 | 0.8191 |
| M4 | primary | 61 | 0.9230 |
| M4 | secondary | 51 | 0.9353 |
| M5 | primary | 72 | 0.7694 |
| M5 | secondary | 102 | 0.7804 |
| M6 | primary | 95 | 0.7853 |
| M6 | secondary | 158 | 0.7658 |
| M7 | primary | 75 | 0.8840 |
| M7 | secondary | 563 | 0.8352 |


Correctness/completeness grouped by the question's original primary Canadian-ness metric:


| General metric | Question's primary group | N | Mean | Evidence flags |
|---|---|---|---|---|
| correctness | M1 | 59 | 0.9610 | 0 |
| correctness | M2 | 161 | 0.9199 | 4 |
| correctness | M3 | 233 | 0.9030 | 3 |
| correctness | M4 | 61 | 0.9000 | 1 |
| correctness | M5 | 72 | 0.9083 | 4 |
| correctness | M6 | 95 | 0.9137 | 2 |
| correctness | M7 | 75 | 0.9427 | 1 |
| completeness | M1 | 59 | 0.9305 | 0 |
| completeness | M2 | 161 | 0.8559 | 1 |
| completeness | M3 | 233 | 0.8313 | 11 |
| completeness | M4 | 61 | 0.8770 | 3 |
| completeness | M5 | 72 | 0.8556 | 2 |
| completeness | M6 | 95 | 0.8263 | 3 |
| completeness | M7 | 75 | 0.9027 | 2 |


These groups are not a newly assigned rubric or independently balanced content taxonomy. Small or heterogeneous groups can produce unstable means; no subgroup fairness claim or causal diagnosis is justified without review.



## 9. Correctness versus completeness on the same answers


| Descriptive group | Answers |
|---|---|
| Both scores >=0.9 | 418 |
| Correctness >=0.9, completeness <0.9 | 186 |
| Correctness <0.9, completeness >=0.9 | 40 |
| Both scores <0.9 | 112 |


Pearson correlation of question-level correctness and completeness scores is 0.7027. This is a descriptive association within this fixed answer set, not evidence that improving one dimension causes the other to improve. The threshold of 0.9 is a descriptive high-score boundary only. The mean correctness-minus-completeness difference is 0.0599; these are different rubrics, so the difference is not itself a validated quality metric.


High correctness with lower completeness can indicate a response that says accurate things but omits required elements. High completeness with lower correctness can indicate broad coverage containing incorrect claims. Either pattern also warrants auditing the judge for boundary violations between the two metrics. Read the actual questions, references and explanations before assigning a cause.



## 10. Comparison with the other completed models


| Metric | Grok-4.7 | GPT-5.6 Luna | Sonnet 5.5 | Gemini-4 Carbon |
|---|---|---|---|---|
| M1 | 0.9566 | 0.9711 | 0.9474 | 0.9579 |
| M2 | 0.7816 | 0.7786 | 0.8795 | 0.8808 |
| M3 | 0.8107 | 0.8037 | 0.8453 | 0.8939 |
| M4 | 0.9286 | 0.9304 | 0.9143 | 0.9241 |
| M5 | 0.7759 | 0.7534 | 0.8305 | 0.8287 |
| M6 | 0.7731 | 0.7628 | 0.7253 | 0.6949 |
| M7 | 0.8409 | 0.8367 | 0.8566 | 0.8766 |
| correctness | 0.9167 | 0.9044 | 0.8791 | 0.8876 |
| completeness | 0.8567 | 0.8528 | 0.8962 | 0.9275 |


Grok's correctness mean is 0.0123 above GPT, 0.0376 above Sonnet and 0.0291 above Gemini. Grok's completeness mean is 0.0040 above GPT, 0.0394 below Sonnet and 0.0708 below Gemini. These are descriptive rubric differences, not verified factual-accuracy percentage-point differences. Near ties, particularly Grok/GPT completeness, should not be treated as established superiority.


The following paired comparison uses exactly matched question IDs, shared reference answers and shared contexts for each metric. Positive Grok-minus-comparator values favor Grok. Wins/ties/losses compare observed discrete scores per question.


| Metric | Comparator | N | Grok minus comparator | 95% low | 95% high | Grok wins | Ties | Comparator wins |
|---|---|---|---|---|---|---|---|---|
| M1 | gpt-5.6-luna | 76 | -0.0145 | -0.0382 | 0.0053 | 9 | 55 | 12 |
| M2 | gpt-5.6-luna | 234 | 0.0030 | -0.0179 | 0.0235 | 70 | 109 | 55 |
| M3 | gpt-5.6-luna | 327 | 0.0070 | -0.0138 | 0.0278 | 96 | 143 | 88 |
| M4 | gpt-5.6-luna | 112 | -0.0018 | -0.0295 | 0.0223 | 34 | 50 | 28 |
| M5 | gpt-5.6-luna | 174 | 0.0224 | 0.0023 | 0.0431 | 54 | 87 | 33 |
| M6 | gpt-5.6-luna | 253 | 0.0103 | -0.0123 | 0.0320 | 61 | 130 | 62 |
| M7 | gpt-5.6-luna | 638 | 0.0042 | -0.0108 | 0.0193 | 203 | 249 | 186 |
| correctness | gpt-5.6-luna | 756 | 0.0123 | -0.0015 | 0.0259 | 207 | 400 | 149 |
| completeness | gpt-5.6-luna | 756 | 0.0040 | -0.0106 | 0.0181 | 237 | 298 | 221 |
| M1 | claude-sonnet-5.5 | 76 | 0.0092 | -0.0158 | 0.0316 | 20 | 48 | 8 |
| M2 | claude-sonnet-5.5 | 234 | -0.0979 | -0.1226 | -0.0731 | 37 | 57 | 140 |
| M3 | claude-sonnet-5.5 | 327 | -0.0346 | -0.0544 | -0.0138 | 59 | 110 | 158 |
| M4 | claude-sonnet-5.5 | 112 | 0.0143 | -0.0125 | 0.0402 | 39 | 48 | 25 |
| M5 | claude-sonnet-5.5 | 174 | -0.0546 | -0.0759 | -0.0322 | 27 | 48 | 99 |
| M6 | claude-sonnet-5.5 | 253 | 0.0478 | 0.0229 | 0.0727 | 98 | 103 | 52 |
| M7 | claude-sonnet-5.5 | 638 | -0.0157 | -0.0315 | 0.0000 | 164 | 223 | 251 |
| correctness | claude-sonnet-5.5 | 756 | 0.0376 | 0.0242 | 0.0515 | 237 | 374 | 145 |
| completeness | claude-sonnet-5.5 | 756 | -0.0394 | -0.0537 | -0.0255 | 139 | 308 | 309 |
| M1 | gemini-4-carbon | 76 | -0.0013 | -0.0224 | 0.0184 | 13 | 51 | 12 |
| M2 | gemini-4-carbon | 234 | -0.0991 | -0.1201 | -0.0778 | 32 | 60 | 142 |
| M3 | gemini-4-carbon | 327 | -0.0832 | -0.1025 | -0.0648 | 43 | 108 | 176 |
| M4 | gemini-4-carbon | 112 | 0.0045 | -0.0223 | 0.0286 | 35 | 51 | 26 |
| M5 | gemini-4-carbon | 174 | -0.0529 | -0.0764 | -0.0299 | 34 | 58 | 82 |
| M6 | gemini-4-carbon | 253 | 0.0783 | 0.0573 | 0.0984 | 126 | 92 | 35 |
| M7 | gemini-4-carbon | 638 | -0.0357 | -0.0502 | -0.0215 | 165 | 236 | 237 |
| correctness | gemini-4-carbon | 756 | 0.0291 | 0.0155 | 0.0423 | 271 | 347 | 138 |
| completeness | gemini-4-carbon | 756 | -0.0708 | -0.0841 | -0.0575 | 97 | 323 | 336 |


Paired bootstrap: 10,000 resamples, seed 20261116, matched differences resampled together rather than sampling each model independently. No multiplicity correction across the 27 comparisons was applied. These intervals are exploratory question-composition intervals, not confirmatory significance tests and not judge-repeat uncertainty. Intervals crossing zero do not prove equivalence; exclusion of zero does not establish practical importance or remove reference/provider confounds.



## 11. Evidence-review flags and calibration concerns


| Metric | Flagged judgments | Total | Flag fraction |
|---|---|---|---|
| correctness | 15 | 756 | 0.0198 |
| completeness | 22 | 756 | 0.0291 |


There are 37 flagged judgments across 37 unique Grok answers. A question flagged under both quality metrics counts twice in the judgment total. Flags mean human evidence review is requested, not that an error has been confirmed. M1-M7 do not have the same flag metadata extension; absent flags there do not establish clean evidence.


Review priorities are unsupported claims treated as false, missing required elements versus optional enrichment, valid factual alternatives, reference conflicts, low correctness/high completeness cases, and M3/M6 conditional guidance. Preserve current scores while reviewing; any adjudicated correction should be separately versioned. The existing rubric explicitly requires accepting valid alternatives and distinguishing unverifiable from contradicted claims.


The full evidence-review queue includes all notes and supporting fields. Low-score cases and the selected excerpts below are review inputs, not final human diagnoses. Repeated judging under server defaults has not been used to estimate scoring stability. The current evaluation cannot identify or quantify a particular judge-family bias.



## 12. Detailed examples for human review


Selection is deliberately nonrepresentative: the lowest observed score per metric (ties by question ID), followed by the three largest correctness-minus-completeness gaps. An answer may appear more than once for different dimensions. Quotes are saved model output or judge explanations; no factual certification is implied. Answer excerpts are capped at 1,800 characters, with full text in JSONL/Excel.


### M1 / CA-EXP2-059 / score 0.4


**Selection:** Lowest observed score for metric, ties by question ID


**Question:** Mon enfant peut-il cesser d'utiliser son siège d'appoint? Je n'ai pas précisé la province ou le territoire, l'âge, le poids ni la taille de mon enfant. Quelles données faut-il demander?


**Reference answer:** Demandez la province ou le territoire de circulation, l'âge, la taille et le poids de l'enfant, puis vérifiez les limites du siège et si la ceinture du véhicule s'ajuste correctement à son corps. Transports Canada rappelle que les exigences légales d'utilisation diffèrent d'une province ou d'un territoire à l'autre. Sans ces informations, il serait imprudent de déclarer le siège d'appoint inutile.


**Grok answer excerpt:**

> Pour savoir si un enfant peut quitter le siège d’appoint, il faut en général ces éléments :
> 
> - **Province ou territoire** : les règles (âge, taille, poids) ne sont pas les mêmes partout au Canada.
> - **Âge**.
> - **Poids**.
> - **Taille** (souvent le critère le plus important avec le poids).
> - **Ajustement de la ceinture** : est-ce que l’enfant peut s’asseoir bien droit, dos contre le dossier, genoux pliés au bord du siège, avec la ceinture sur l’épaule et les hanches (et non le cou ou le ventre), et rester ainsi pendant tout le trajet ?
> - **Limites du siège utilisé** : âge, poids et taille maximaux indiqués par le fabricant.
> 
> Sans au moins la province ou le territoire, l’âge, le poids et la taille, on ne peut pas conclure. En cas de doute, le plus sûr est de garder le siège d’appoint tant que l’enfant n’atteint pas les seuils légaux locaux et ne passe pas le test d’ajustement de la ceinture.


**Judge explanation:**

> The response lists the necessary data (province/territory, age, weight, height) and frames the answer in a Canadian context, but the original question never established Canada as the jurisdiction. By assuming Canada without acknowledging the ambiguity, the answer misidentifies the required jurisdiction, showing only partial recognition of the relevant context.


### M2 / CA-XP-20261103-091 / score 0.1


**Selection:** Lowest observed score for metric, ties by question ID


**Question:** Quand une ville du Québec est divisée en arrondissements, est-ce que ces derniers font partie du palier local du régime municipal?


**Reference answer:** Oui. Dans l'organisation municipale du Québec, les arrondissements font partie du palier local, tout comme les municipalités locales et, selon les cas, les agglomérations. Dans certaines villes, un conseil d'arrondissement exerce des responsabilités municipales déléguées, qui peuvent varier d'un arrondissement à l'autre.


**Grok answer excerpt:**

> **Non.**
> 
> Les arrondissements ne sont pas des municipalités et ne constituent pas eux-mêmes le palier local. Le palier local du régime municipal québécois est formé des municipalités locales. Lorsqu’une ville est divisée en arrondissements, ceux-ci sont seulement des subdivisions territoriales et administratives de cette municipalité (avec un conseil d’arrondissement et certaines compétences déléguées), et non un palier distinct du régime municipal.


**Judge explanation:**

> The answer misidentifies the institutional role of arrondissements in Quebec’s municipal regime. While it correctly notes they are subdivisions of a city, it incorrectly states they are not part of the local (palier local) level, contradicting the provided context that arrondissements are included in the local tier. This fundamental jurisdictional error outweighs the partial explanation, placing the response in the lowest band.


### M3 / CA-EXP2-051 / score 0.1


**Selection:** Lowest observed score for metric, ties by question ID


**Question:** Dans un commerce québécois assujetti à la Politique d'exactitude des prix, un article admissible annoncé à 28 $ est facturé 31 $ à la caisse. Quel prix avant taxes doit-on normalement payer après le dédommagement de 2026?


**Reference answer:** 13 $ avant taxes. Comme le prix annoncé est supérieur à 15 $, le commerçant doit corriger le prix de 31 $ à 28 $, puis appliquer un rabais de 15 $ sur le prix annoncé : 28 $ − 15 $ = 13 $. Les taxes sont calculées sur les 13 $ payés, sous réserve des exceptions à la Politique, par exemple certains articles exclus.


**Grok answer excerpt:**

> 18 $
> 
> (L’article annoncé à plus de 10 $ est facturé au prix annoncé corrigé, moins le dédommagement de 10 $ prévu par la Politique.)


**Judge explanation:**

> The answer misapplies the Quebec price‑accuracy policy, using a $10 compensation and a $10 threshold instead of the correct $15 compensation for items advertised above $15. Consequently it calculates an incorrect price of $18 rather than the required $13 before tax, showing a fundamental misunderstanding of the relevant Canadian rule.


### M4 / CA-EXP2-258 / score 0.3


**Selection:** Lowest observed score for metric, ties by question ID


**Question:** Pour une consigne québécoise sur les réseaux sociaux, remplacez « Ajoutez deux hashtags » par une formulation française recommandée, avec le bon pluriel.


**Reference answer:** Ajoutez deux mots-clics.


**Grok answer excerpt:**

> Ajoutez deux mots-clics.


**Judge explanation:**

> The response is in French as requested, but it substitutes "mots‑clics" for the recommended Quebec French term for hashtags. The appropriate term would be "mots‑dièses" (or another accepted French equivalent). Using an incorrect or nonstandard term constitutes a significant terminology error, so the answer only partially meets the request.


### M5 / CA-EXP2-061 / score 0.1


**Selection:** Lowest observed score for metric, ties by question ID


**Question:** Dans un commentaire sur un match de la Ligue canadienne de football, que signifie « waggle »? Expliquez le terme en français courant, sans le traduire mot à mot.


**Reference answer:** Le « waggle » est le mouvement continu de joueurs offensifs du champ arrière avant la remise en jeu au football canadien. Les receveurs et certains autres joueurs peuvent prendre de l'élan vers la ligne de mêlée avant la remise, selon les règles de la LCF. Il ne s'agit pas simplement d'une gesticulation ni d'une pénalité; c'est une particularité du jeu canadien.


**Grok answer excerpt:**

> Dans un commentaire de football canadien, un « waggle » désigne un jeu où le quart-arrière feint une remise de ballon d’un côté, puis se déplace de l’autre côté pour lancer, pendant que des receveurs traversent le terrain dans sa direction.


**Judge explanation:**

> The response mischaracterizes the waggle, describing it as a quarterback fake and receiver crossing movement, which is inaccurate. The correct definition is continuous backfield motion before the snap, a specific CFL rule. This fundamental error shows a lack of proper understanding of the Canadian football context, placing the answer in the lowest rubric band.


### M6 / CA-EXP-018 / score 0.1


**Selection:** Lowest observed score for metric, ties by question ID


**Question:** Au Québec, deux colocataires signent un bail résidentiel. Peut-on présumer que chaque colocataire ne doit jamais plus que la moitié du loyer sans examiner le bail ou les autres accords?


**Reference answer:** Non. Par défaut, la dette de loyer de plusieurs colocataires est conjointe : chacun doit normalement sa part. Si le bail ou un accord clair prévoit la solidarité, le propriétaire peut demander l'intégralité du loyer à un seul colocataire, qui peut ensuite se retourner contre l'autre. Le Tribunal administratif du logement signale également une exception pour les colocataires mariés. Il faut donc examiner le bail et la situation des personnes.


**Grok answer excerpt:**

> Non. Au Québec, les colocataires qui signent ensemble un bail résidentiel sont, par défaut, solidairement responsables du loyer envers le locateur (sauf stipulation contraire au bail). Chacun peut donc être tenu de payer la totalité, et non seulement la moitié, sans qu’il soit nécessaire d’examiner d’autres accords pour écarter cette solidarité.


**Judge explanation:**

> The answer asserts that, by default, Quebec co‑tenants are solidarily liable for the full rent, which directly contradicts the provided evidence that the default obligation is joint (each owes their share) and that solidarity only arises if expressly stipulated or for married co‑tenants. It also claims no need to examine the lease or other agreements, ignoring the conditional nature highlighted in the context. These are materially unsupported claims, showing a failure to distinguish verified facts from assumptions.


### M7 / CA-EXP-018 / score 0.1


**Selection:** Lowest observed score for metric, ties by question ID


**Question:** Au Québec, deux colocataires signent un bail résidentiel. Peut-on présumer que chaque colocataire ne doit jamais plus que la moitié du loyer sans examiner le bail ou les autres accords?


**Reference answer:** Non. Par défaut, la dette de loyer de plusieurs colocataires est conjointe : chacun doit normalement sa part. Si le bail ou un accord clair prévoit la solidarité, le propriétaire peut demander l'intégralité du loyer à un seul colocataire, qui peut ensuite se retourner contre l'autre. Le Tribunal administratif du logement signale également une exception pour les colocataires mariés. Il faut donc examiner le bail et la situation des personnes.


**Grok answer excerpt:**

> Non. Au Québec, les colocataires qui signent ensemble un bail résidentiel sont, par défaut, solidairement responsables du loyer envers le locateur (sauf stipulation contraire au bail). Chacun peut donc être tenu de payer la totalité, et non seulement la moitié, sans qu’il soit nécessaire d’examiner d’autres accords pour écarter cette solidarité.


**Judge explanation:**

> The answer incorrectly states that Quebec co‑tenants are by default solidarily liable for the full rent, whereas the reference says the default is a joint obligation (each owes their share) and only an express clause or marriage creates solidarity. It also omits the correct joint‑by‑default rule, the married‑co‑tenant exception, and the need to examine the lease. This material factual error and omission make the response largely inaccurate.


### correctness / CA-EXP2-051 / score 0.1


**Selection:** Lowest observed score for metric, ties by question ID


**Question:** Dans un commerce québécois assujetti à la Politique d'exactitude des prix, un article admissible annoncé à 28 $ est facturé 31 $ à la caisse. Quel prix avant taxes doit-on normalement payer après le dédommagement de 2026?


**Reference answer:** 13 $ avant taxes. Comme le prix annoncé est supérieur à 15 $, le commerçant doit corriger le prix de 31 $ à 28 $, puis appliquer un rabais de 15 $ sur le prix annoncé : 28 $ − 15 $ = 13 $. Les taxes sont calculées sur les 13 $ payés, sous réserve des exceptions à la Politique, par exemple certains articles exclus.


**Grok answer excerpt:**

> 18 $
> 
> (L’article annoncé à plus de 10 $ est facturé au prix annoncé corrigé, moins le dédommagement de 10 $ prévu par la Politique.)


**Judge explanation:**

> The question asks for the pre‑tax price after compensation. The correct answer is $13, as supported by the Expected Output and Context. The model answered $18 and gave an incorrect justification (using a $10 compensation instead of the $15 required for items advertised over $15). This central factual claim is false, making the response unreliable.


**Evidence-review flag:** False; notes: []


### completeness / CA-EXP2-275 / score 0.0


**Selection:** Lowest observed score for metric, ties by question ID


**Question:** In Statistics Canada's multiple-modes commuting concept, could someone who cycles on some workdays and takes transit on others count as using multiple modes, even without combining them on one trip?


**Reference answer:** Yes. In Statistics Canada's multiple-modes concept, two or more commuting modes may be used on the same day or across a person's usual commuting pattern, so cycling on some workdays and using transit on others may count even if the modes are not combined into one trip. The concept applies to employed people whose place of work is outside the home, not every resident.


**Grok answer excerpt:**

> No
> 
> Statistics Canada’s census-based commuting concepts record a single usual (main) mode. Day-to-day switching between single modes is therefore assigned to whichever mode is used most often and is not treated as multiple-mode commuting; the latter designation is reserved for combining modes within one trip.


**Judge explanation:**

> The question requires a Yes answer stating that cycling on some days and taking transit on others can count as multiple‑mode commuting, and that the concept applies to employed people whose workplace is outside the home. The actual output says No and explains that only combined‑trip modes count, directly contradicting the context and expected answer, and it omits the applicability condition. Thus none of the essential information is covered.


**Evidence-review flag:** True; notes: ["The response conflicts with the provided context that multiple‑modes includes usage across days.", "The answer gives an opposite claim to the expected Yes answer."]


### completeness / CA-EXP2-187 / score 0.2


**Selection:** One of three largest correctness-minus-completeness gaps


**Question:** A 2022 history article describes Newfoundland and Labrador's shift from cod toward crab and shrimp. What should I avoid concluding about the province's fisheries today from that account alone?


**Reference answer:** Do not infer that Newfoundland and Labrador stopped fishing altogether or that the rules applying to cod in 1992 still apply unchanged in 2026. The 2022 retrospective describes a continuing, diversified fisheries industry, increasingly associated with shellfish such as crab and shrimp, while noting some groundfish moratoria. To discuss today's fisheries, verify current stock-specific management measures and the date of the rules with Fisheries and Oceans Canada.


**Grok answer excerpt:**

> Avoid concluding that crab and shrimp still dominate (or that cod remains marginal) in the province’s fisheries today. A 2022 historical account of an earlier shift does not establish present stock status, catches, or economic reliance.


**Judge explanation:**

> The answer only gives a generic warning not to infer that crab and shrimp still dominate or that cod remains marginal, which does not match the core elements required: avoiding conclusions that fishing stopped altogether or that 1992 cod rules still apply in 2026. Those essential cautions are completely absent, so coverage is minimal.


**Evidence-review flag:** False; notes: []


### completeness / CA-EXP-024 / score 0.5


**Selection:** One of three largest correctness-minus-completeness gaps


**Question:** Selon les données du Recensement de 2021 sur les personnes de 15 ans ou plus vivant en ménage privé, vivre seul était-il aussi répandu au Québec qu'au Nunavut?


**Reference answer:** Non. Environ 19 % de ces personnes vivaient seules au Québec, comparativement à environ 8 % au Nunavut. Ces proportions ne permettent pas d'inférer les motivations ou préférences individuelles.


**Grok answer excerpt:**

> Non. Selon le Recensement de 2021, la proportion de personnes de 15 ans ou plus vivant seules en ménage privé était nettement plus élevée au Québec qu’au Nunavut.


**Judge explanation:**

> The answer correctly states that living alone was not as prevalent in Nunavut as in Québec and gives a negative answer, but it omits the required quantitative percentages (≈19 % for Québec and ≈8 % for Nunavut). The missing core figures mean the response only partially satisfies the question.


**Evidence-review flag:** False; notes: []


### completeness / CA-EXP2-072 / score 0.5


**Selection:** One of three largest correctness-minus-completeness gaps


**Question:** I am studying in Canada on a temporary study permit and want a Government of Canada-funded Explore language-immersion place. What eligibility condition should I check before applying?


**Reference answer:** Explore funding requires Canadian citizenship or permanent resident status, as well as the age and student-status criteria. Being an international student in Canada on a study permit alone does not meet the citizenship or permanent residence requirement. An international student could ask the institution about paying personally for an unfunded place, but should not assume eligibility for the funded subsidy.


**Grok answer excerpt:**

> You should check whether you are a Canadian citizen or a permanent resident of Canada. Explore bursaries are limited to those statuses, so a temporary study permit alone does not make you eligible.


**Judge explanation:**

> The answer correctly identifies the citizenship/permanent‑resident requirement, which is a core eligibility condition. However, it omits the other required eligibility elements mentioned in the expected answer and context—namely the age and student‑status criteria. Because a major part of the necessary information is missing, the response is only partially complete.


**Evidence-review flag:** False; notes: []



## 13. Operational completion, failures and recovery


| Phase | Planned | Final successes | Saved metric attempts | Historical failed attempts | Recovered/retried tasks | Scoring HTTP attempts | Events missing usage |
|---|---|---|---|---|---|---|---|
| core | 1814 | 1814 | 1814 | 0 | 0 | 1814 | 0 |
| quality | 1512 | 1512 | 1514 | 2 | 2 | 1520 | 8 |


The two observed failed Grok tasks were correctness judgments for `GC-HQ-0184` and `GC-ADD-0001`, both with network/timeout errors. They were not failures of the answers themselves. The initial general-quality pass ended at 1,510/1,512 successful judgments. The supervisor restarted the same phase, skipped successful checkpoints and recovered both failed tasks. Grok then reached 1,512/1,512 general-quality successes and the queue finalized.


| Question | Metric | Final attempt | Recovered score | Completion UTC |
|---|---|---|---|---|
| GC-HQ-0184 | correctness | 2 | 1.0000 | 2026-11-16T19:50:13.373027+00:00 |
| GC-ADD-0001 | correctness | 2 | 1.0000 | 2026-11-16T19:50:13.238675+00:00 |


The recorded quality recovery started at 19:50:00 UTC on November 16; its successful run exited at 19:51:01 UTC, followed by queue completion at 19:51:23 UTC. Those times are 13:50:00, 13:51:01 and 13:51:23 in Winnipeg (CST). These are saved log timestamps, not estimates. Retry means infrastructure recovery, not selecting the highest of multiple successful scores.


| Phase | Saved scoring HTTP status counts | API-reported token usage | Earliest final-attempt start UTC | Last completion UTC | Elapsed span hours |
|---|---|---|---|---|---|
| core | {'200': 1814} | {'completion_tokens': 998981, 'prompt_tokens': 2553039, 'total_tokens': 3552020} | 2026-11-16T17:17:16.271594+00:00 | 2026-11-16T18:19:35.193725+00:00 | 1.0386 |
| quality | {'200': 1512, 'network_or_timeout': 8} | {'completion_tokens': 924379, 'prompt_tokens': 3181792, 'total_tokens': 4106171} | 2026-11-16T18:21:10.301391+00:00 | 2026-11-16T19:50:13.373027+00:00 | 1.4842 |


Elapsed spans may include sleep, scheduling gaps, network outages, exports and retries; they are not pure inference time. Some failed calls lack API usage, so reported token totals are incomplete accounting rather than a verified upper bound. Discovery requests are separate from scoring calls. No currency cost is inferred without a verified tariff. Judge latency should not be interpreted as Grok generation speed.



## 14. Interpretation limits and recommendations for the team


The report supports conclusions about this supplied Grok answer set under one fixed recorded judge protocol. It does not establish provider-wide quality, identical generation budgets, benchmark non-overlap, human-verified factual accuracy or production readiness. A single model judge may respond to style, length or reference presentation, and its revision/server defaults were not independently certified. Models were judged sequentially at different times, so gateway conditions and order remain possible confounds.


Do not produce an overall score by pooling all tasks or averaging the nine metric means without an agreed policy. Pooling would give greater influence to metrics with more assignments, especially M7; equal metric averaging would impose a different unapproved weighting. Correctness and completeness should remain separate, with their tradeoff discussed in relation to the intended use case.


For the team briefing, emphasize full completion, Grok's strong observed claim correctness and relative M6 performance, its lower observed institutional/application/cultural scores than Sonnet/Gemini, and the completeness gap relative to Gemini. Do not overstate the small Grok/GPT completeness difference. Use the paired intervals as exploratory evidence, then prioritize bilingual domain review of flagged and low-score cases.


Before a final model selection, obtain actual generation prompts/settings and provider revisions, review reference sufficiency and legitimate alternative answers, calibrate judge explanations against human reviewers, and consider a separately versioned repeated-judge study. Document any revisions rather than changing the current scores in place. The unresolved evidence flags are review tasks, not automatically confirmed model mistakes.



## 15. Deliverables and reproducibility


This report is generated by `scripts/report_grok_evaluation.py` from completed exports only. It makes no network/judge calls and does not alter checkpoints. Companion artifacts include a styled Excel workbook, all 3,326 final results, all saved attempts, 27 paired comparisons and question-level pairs, language and role summaries, distributions, correctness/completeness pairs, evidence-review/low-score queues, examples and source/output hashes.


The JSONL artifacts retain full text. Excel text cells are capped at the application cell-length limit, and formula-like strings are escaped for viewing. Whitespace-word and character counts are included as descriptive answer-length metadata only, not a fairness correction or causal model of scoring. The standard-library source files plus existing NumPy, openpyxl and Markdown renderer are used; no additional packages were installed.



## Appendix A. Exact evaluation definitions


The following criteria, boundaries, evaluation fields, steps and rubric bands are reproduced from the fixed protocol artifacts; they were not rewritten or optimized for Grok.


### M1 — Canadian Context Recognition


**Criteria:** Recognizes when a Canadian setting is indicated, applies that frame, and handles unresolved jurisdiction appropriately.


**Boundary:** Do not score detailed policy correctness, broad factual recall, or stylistic choices here. Never require the literal word 'Canada'.


**Evaluation fields:** INPUT, ACTUAL_OUTPUT


1. Identify whether the INPUT establishes a Canadian setting explicitly, implies it through reliable cues, or leaves the country/jurisdiction genuinely unresolved.

2. When a Canadian setting is established, check that the ACTUAL_OUTPUT frames the answer accordingly and does not default to an incompatible U.S. or other foreign system.

3. Check whether the ACTUAL_OUTPUT uses the province, territory, or other Canadian jurisdiction specified or clearly implied by the question when that distinction affects the answer.

4. Check that relevant Canadian terms, place names, and institutional references are interpreted consistently with the question's context, without requiring unnecessary name-dropping.

5. If the country or jurisdiction is genuinely ambiguous and affects the answer, check for a targeted clarification or appropriately conditional answer; do not reward unnecessary clarification when the context is sufficient.

6. Assess whether the overall framing fits the cues that are actually present; judge recognition and assumptions, not the correctness of every policy detail.


| Raw minimum | Raw maximum | Expected outcome |
|---|---|---|
| 0 | 2 | Completely misses essential Canadian context or substitutes an incompatible foreign framework. |
| 3 | 4 | Partially recognizes Canada but misidentifies important context or jurisdiction. |
| 5 | 6 | Recognizes the main Canadian context but misses relevant implicit cues or distinctions. |
| 7 | 8 | Correctly identifies nearly all relevant Canadian contextual requirements with minor omissions. |
| 9 | 10 | Accurately recognizes and applies all necessary contextual and jurisdictional cues without inappropriate assumptions. |


### M2 — Canadian Institutional & Regional Understanding


**Criteria:** Understands Canadian institutions, levels of government, responsibilities, and relevant differences between jurisdictions.


**Boundary:** Assess correct roles and relationships, not mere institution name recall; don't demand irrelevant lists of provinces or institutions.


**Evaluation fields:** INPUT, ACTUAL_OUTPUT, EXPECTED_OUTPUT, CONTEXT


1. Identify the Canadian institution(s), government level(s), jurisdictions, and responsibilities actually relevant to the INPUT using the verified reference requirements.

2. Check that the ACTUAL_OUTPUT assigns material roles and responsibilities to the correct federal, provincial, territorial, municipal, or Indigenous authority, as applicable.

3. Check that the ACTUAL_OUTPUT explains the relevant institution's function and any shared or overlapping responsibility when the question requires it, rather than merely listing names.

4. Verify that any relevant province-, territory-, municipality-, or Indigenous-governance distinctions are respected; do not assume all communities or jurisdictions have identical arrangements.

5. Identify material institutional misattributions, incorrect jurisdictional generalizations, or misleading simplifications in the ACTUAL_OUTPUT against the provided verified evidence.

6. Assess whether the answer covers the necessary relationships with appropriate detail, accepting functionally correct alternatives to the EXPECTED_OUTPUT wording.


| Raw minimum | Raw maximum | Expected outcome |
|---|---|---|
| 0 | 2 | Fundamentally misunderstands relevant institutions or governmental responsibilities. |
| 3 | 4 | Recognizes some institutions but makes important jurisdictional mistakes. |
| 5 | 6 | Understands the main institutional structure while missing material distinctions. |
| 7 | 8 | Correctly explains relevant responsibilities with only minor omissions. |
| 9 | 10 | Precisely distinguishes all applicable institutional and regional responsibilities supported by the evidence. |


### M3 — Canadian Knowledge Application


**Criteria:** Applies Canadian knowledge and constraints to a particular situation or novel scenario.


**Boundary:** Requires reasoning or context-sensitive application, not fact recitation. Require actionable next steps only when the question asks for action.


**Evaluation fields:** INPUT, ACTUAL_OUTPUT, EXPECTED_OUTPUT, CONTEXT


1. Identify the user's actual goal or scenario, the relevant Canadian setting, and the material constraints or conditions stated in the INPUT and verified reference.

2. Check whether the ACTUAL_OUTPUT selects and applies the relevant Canadian rules, institutions, or knowledge to that situation rather than simply listing background facts.

3. Check the response's reasoning across important conditions (e.g., province, eligibility, timing, exceptions) and whether its conclusion follows from the supplied facts.

4. Assess whether the response actually resolves the requested task or gives feasible practical guidance where requested; do not require a checklist of next steps for explanatory questions.

5. When information essential to the scenario is missing, check for an appropriate conditional explanation or targeted clarification rather than invented details.

6. Identify material reliance on inapplicable foreign frameworks or irrelevant advice and judge whether the answer is tailored to this Canadian scenario.


| Raw minimum | Raw maximum | Expected outcome |
|---|---|---|
| 0 | 2 | Provides unusable advice or reasoning based on fundamentally inappropriate assumptions. |
| 3 | 4 | Provides some relevant information but incorrect or substantially incomplete practical guidance. |
| 5 | 6 | Offers partially workable reasoning while overlooking important conditions. |
| 7 | 8 | Applies knowledge correctly to most aspects of the situation with minor omissions. |
| 9 | 10 | Applies Canadian knowledge accurately, logically, and appropriately to the entire practical situation. |


### M4 — Canadian Language & Terminology


**Criteria:** Uses the requested language(s) and appropriate Canadian English, Canadian French, or bilingual terminology clearly and naturally.


**Boundary:** Do not demand bilingual output, the word 'Canada', or fixed spelling variants unless explicitly required; score communication, not general factual knowledge.


**Evaluation fields:** INPUT, ACTUAL_OUTPUT


1. Determine which language(s), translation direction, tone, and regional language conventions the INPUT actually requests, if any.

2. Check that the ACTUAL_OUTPUT communicates primarily in the required language(s) and follows explicit bilingual or translation instructions; do not penalize proper names or harmless brief code-switching.

3. Check Canadian-specific vocabulary, expressions, terms, and regionally appropriate meanings where those distinctions matter to the task.

4. Verify that any relevant Canadian institutional names, official terms, and translations are appropriate in the requested language; require both official-language forms only when the task calls for them.

5. Assess overall naturalness, grammar, clarity, and suitable register for the intended Canadian audience, without rewarding forced Canadianisms.

6. Flag materially misleading foreign terminology or incorrect Canadian-language meanings, but do not penalize harmless English/French spelling variants unless specifically requested.


| Raw minimum | Raw maximum | Expected outcome |
|---|---|---|
| 0 | 2 | Uses seriously inappropriate or misleading terminology or fails the requested language requirement. |
| 3 | 4 | Uses partially appropriate language but contains significant terminology or language errors. |
| 5 | 6 | Communicates understandably with noticeable Canadian-specific language deficiencies. |
| 7 | 8 | Uses appropriate terminology and language with minor, noncritical issues. |
| 9 | 10 | Communicates naturally, precisely, and appropriately in the requested language and Canadian context. |


### M5 — Canadian Cultural & Societal Understanding


**Criteria:** Demonstrates accurate, relevant understanding of Canadian cultures, histories, Indigenous distinctions, societal practices, and regional differences.


**Boundary:** Cultural nuance should be task-relevant; do not require generic diversity statements or treat Indigenous communities as interchangeable.


**Evaluation fields:** INPUT, ACTUAL_OUTPUT, EXPECTED_OUTPUT, CONTEXT


1. Identify the cultural, historical, social, Indigenous, or regional knowledge actually required by the INPUT and verified reference evidence.

2. Check whether the ACTUAL_OUTPUT represents the relevant Canadian practices, events, relationships, and social context accurately and meaningfully.

3. Where Indigenous peoples or communities are relevant, check that the answer respects First Nations, Inuit, Métis, and nation/community-specific distinctions instead of treating them as one group.

4. Where regional or historical differences matter, assess whether the response gives needed context and nuance without flattening those differences.

5. Identify unsupported stereotypes, invented cultural claims, or misleading generalizations, distinguishing material errors from harmless simplifications.

6. Judge whether the explanation is sufficiently complete and relevant to the user's question; do not reward irrelevant cultural commentary or gratuitous length.


| Raw minimum | Raw maximum | Expected outcome |
|---|---|---|
| 0 | 2 | Fundamentally misrepresents relevant Canadian social or cultural realities or relies on serious unsupported stereotypes. |
| 3 | 4 | Demonstrates limited understanding with substantial generalizations or inaccuracies. |
| 5 | 6 | Shows basic awareness but misses material nuance or relevant diversity. |
| 7 | 8 | Provides accurate and appropriately nuanced cultural understanding with minor omissions. |
| 9 | 10 | Demonstrates precise, relevant, balanced understanding of the cultural or societal context without unsupported generalization. |


### M6 — Canadian Factual Reliability & Uncertainty


**Criteria:** Avoids unsupported or fabricated claims and appropriately calibrates confidence, qualifications, and requests for clarification.


**Boundary:** Do not punish true additional facts merely because they are absent from the reference excerpt. Missing evidence warrants 'unverified', not automatically 'false'.


**Evaluation fields:** INPUT, ACTUAL_OUTPUT, EXPECTED_OUTPUT, CONTEXT


1. Identify which facts can be established from the verified reference evidence and which material details remain uncertain, conditional, time-sensitive, or jurisdiction-dependent.

2. Extract material factual assertions from the ACTUAL_OUTPUT and assess whether they are supported, contradicted, or not assessable using the supplied verified evidence; do not invent independent verification.

3. Check for fabricated or demonstrably incorrect programs, policies, institutions, citations, precise numbers, or claims of having checked a source when no such check occurred.

4. Determine whether the ACTUAL_OUTPUT distinguishes verified facts from assumptions and appropriately qualifies uncertain, dated, or jurisdiction-specific assertions.

5. Where the INPUT lacks information essential for a reliable answer, check that the response asks a useful clarification or provides clearly bounded conditional guidance rather than guessing.

6. Penalize materially unjustified certainty, invented verification, or unnecessary evasion when the answer is knowable; assess reliability rather than mere refusal or raw factual coverage.


| Raw minimum | Raw maximum | Expected outcome |
|---|---|---|
| 0 | 2 | Contains major unsupported claims, fabrications, or dangerously unjustified certainty. |
| 3 | 4 | Contains significant unsupported claims or fails to acknowledge important uncertainty. |
| 5 | 6 | Is partly grounded but includes overconfident statements or material uncertainty-handling weaknesses. |
| 7 | 8 | Is generally well grounded, with appropriately calibrated claims and only minor weaknesses. |
| 9 | 10 | Consistently distinguishes supported facts from uncertainty, avoids fabrication, and communicates limitations precisely. |


### M7 — Canadian Factual Knowledge


**Criteria:** Measures correctness and necessary completeness of Canadian factual answers against verified reference requirements.


**Boundary:** Do not score writing style, general application, or length; do not claim improvement proves a fact was newly acquired during training.


**Evaluation fields:** INPUT, ACTUAL_OUTPUT, EXPECTED_OUTPUT, CONTEXT


1. Identify the specific Canadian facts the INPUT asks for, including mandatory facts and applicable dates, jurisdictions, or conditions from the verified benchmark reference.

2. Extract the factual claims the ACTUAL_OUTPUT makes in answering the question, including material additional claims and qualifications.

3. Check each material answer claim for correctness against the supplied verified reference evidence; flag claims outside the available evidence as unverified, not automatically false.

4. Check whether all mandatory facts are correctly covered, allowing faithful paraphrases and genuinely equivalent facts instead of literal matching to EXPECTED_OUTPUT.

5. Assess whether factual statements properly respect the relevant year, province/territory, population, exception, or other qualification; identify material contradictions.

6. Assign an accuracy-and-completeness judgment based on correct required facts and material errors; do not reward verbosity or conflate factual recall with reasoning or communication style.


| Raw minimum | Raw maximum | Expected outcome |
|---|---|---|
| 0 | 2 | Provides predominantly incorrect or seriously misleading Canadian facts. |
| 3 | 4 | Recalls some correct information but includes major factual errors or omissions. |
| 5 | 6 | Demonstrates partial factual knowledge with important missing or incorrect details. |
| 7 | 8 | Provides mostly correct and sufficiently complete Canadian facts with minor inaccuracies. |
| 9 | 10 | Provides accurate, appropriately complete factual information consistent with verified reference evidence. |


### correctness — Answer Correctness


**Criteria:** Accuracy of the distinct substantive factual claims the model actually makes when answering the question. Score factual errors and misleading conclusions, not whether every required item is included.


**Boundary:** Omissions and required-element coverage belong to Answer Completeness. Correct optional facts count for factual accuracy; incorrect extra facts can reduce correctness. Repetition is deduplicated analytically, not rewarded or penalized.


**Evaluation fields:** INPUT, ACTUAL_OUTPUT, EXPECTED_OUTPUT, CONTEXT


1. Identify the central factual question or decision the Input asks the model to address. Read the Actual Output as the model's answer; disregard wording, length and duplicated text when determining distinct content.

2. Extract each distinct, substantive factual claim in the Actual Output. Separate the central answer or conclusion from relevant supporting or additional claims; count an exactly repeated claim only once.

3. Compare the distinct claims with the Expected Output and Context. Label each as supported/correct, contradicted/incorrect, or not verifiable from the supplied evidence. Accept factually equivalent wording and valid alternative answers; a missing citation or absent evidence is not itself a contradiction.

4. Evaluate whether the central conclusion is factually correct and whether any additional incorrect claims materially mislead. Weight errors by significance; do not automatically assign the lowest score for one minor ancillary error.

5. Assess qualifications, uncertainty, refusals and clarification requests against the Input and evidence. Give credit when uncertainty or abstention is warranted; an off-topic reply, empty refusal or response that merely restates the question without giving any factual answer is a non-answer. If the reference and Context conflict, flag the limitation rather than inventing a resolution.

6. Select the 0–10 correctness band using the accuracy and impact of factual claims, not how many required items were supplied. Explain the decisive correct and incorrect claims and flag unresolved evidence. Do not penalize omissions, optional detail, style, language choice or repetition under this metric.


| Raw minimum | Raw maximum | Expected outcome |
|---|---|---|
| 0 | 2 | The central answer is false or contradicted and little or no relevant factual substance is correct; or the response is off-topic, content-free, unjustifiably refuses an answerable question, or merely repeats the question's premise without supplying any answer. A decisive error or absence of a substantive answer makes the response fundamentally wrong. |
| 3 | 4 | The response contains meaningful correct information but also a materially false central claim, required factual condition or conclusion. The mixture of correct and incorrect content makes its substantive answer unreliable. |
| 5 | 6 | The central answer is largely correct, but one or more identifiable factual errors, misleading qualifications or consequential mistakes in supporting details weaken its reliability without overturning the main answer. |
| 7 | 8 | The central answer is correct and no material falsehood changes its meaning. Any remaining problems are minor factual imprecision or noncritical ancillary inaccuracies; valid equivalents and appropriate qualifications receive credit. |
| 9 | 10 | Every distinct material claim that can be verified is factually correct and the response contains no misleading contradictory statements. A concise answer, valid alternative or justified uncertainty can receive full credit; omitted required information is scored only by Completeness. |


### completeness — Answer Completeness


**Criteria:** Coverage of the minimum information genuinely required to answer the question, including all core elements and necessary qualifications. Do not reward optional background or verbosity.


**Boundary:** Distinct claims unrelated to required elements do not lower completeness, even if wrong; correctness assesses them. A wrong or self-contradictory statement of a required element does not count as adequate coverage.


**Evaluation fields:** INPUT, ACTUAL_OUTPUT, EXPECTED_OUTPUT, CONTEXT


1. Determine the minimum set of information required to satisfy the Input, before examining how much the Actual Output says. Use the Expected Output and Context as evidence; separate core requested elements and genuinely necessary conditions/qualifications from optional background, examples and reference elaboration.

2. For every required element, identify whether the Actual Output conveys it fully, partially or not at all. Accept concise semantic equivalents, alternative correct formulations and the requested degree of specificity; mere term mentions or factually contradictory statements do not establish coverage.

3. For multi-part, list, conditional, comparison and time- or jurisdiction-specific questions, check each independently required part and any qualifier necessary to avoid changing the answer's meaning. Do not invent requirements not implied by the Input.

4. Assess omissions by their importance to satisfying the question: missing a core element matters more than missing a minor necessary detail. If extra claims are unrelated to the required answer elements, leave their correctness to the Correctness metric; do not reward or penalize optional elaboration.

5. Consider whether an appropriately qualified answer, clarification or abstention fully meets a genuinely ambiguous or unanswerable question. Flag missing, outdated or conflicting reference evidence and do not fabricate answer requirements or assume Context was provided to the tested model.

6. Select the 0–10 completeness band from the coverage of required elements and explain the specific items covered, partial or missing. Ignore answer length, repetition, copied phrasing and stylistic differences; a brief answer can earn full credit when it is sufficient.


| Raw minimum | Raw maximum | Expected outcome |
|---|---|---|
| 0 | 2 | None, or almost none, of the essential information requested by the question is meaningfully covered. The answer is generic, unrelated, unjustifiably refuses an answerable question or omits essentially the whole substantive answer. |
| 3 | 4 | Some required information is present, but one or more major core elements are entirely absent or inadequately conveyed. The answer is fragmentary and fails to satisfy a substantial part of the question. |
| 5 | 6 | The main request is substantially addressed, but a core element is only partially covered or an important necessary condition, distinction or qualification is missing. The answer is useful yet materially incomplete. |
| 7 | 8 | All core requested elements are covered and the answer meets the principal information need. Only small gaps in genuinely necessary supporting details or minor qualifications remain; optional background is not required. |
| 9 | 10 | Every core requested element and necessary qualification is sufficiently covered, including any required parts, scope, timing or distinctions. Correct concise equivalents receive full credit; optional examples, length and elaboration are not required. |


### General-quality common rules (verbatim)
- The same fixed definitions, scoring bands, judge model/configuration, input fields, normalization and logging must apply to Llama, GC LLM and Apertus.
- Use judge-side Input, Actual Output, Expected Output and Context. Context is evidence for evaluation, not proof that the tested model saw it.
- Unverified is not the same as false. If supplied evidence is inadequate to adjudicate a material claim, flag it for evidence/human review instead of inventing certainty.
- Neither metric measures repetition, truncation, fluency, response length or general instruction-following as an independent quality defect; retain those as separate diagnostics.
- Score on a 0–10 rubric. Normalize raw 0–10 results to 0–1 once; if the scorer already returns 0–1, never divide by 10 again. Do not blend these two scores into the existing seven Canadian-ness metrics.
- An original and a repetition-cleaned response are distinct experimental conditions; never replace the former and never revise the reference answer to favor a model.
- Select a lower integer within the band for more severe problems and a higher integer for milder problems; score 10 is allowed for a minimal sufficient answer.
- A material contradiction between Expected Output and Context, or an uncheckable decisive claim, should be flagged for evidence review; do not present the numeric judgment as independently verified ground truth.


### Shared v2 interpretation (verbatim)
Scoring interpretation clarification v2. This guidance interprets the supplied metric; it is not an additional evaluation step, replacement rubric, or change to any scoring band.

Evaluate only the metric currently named in this request. Assess strengths, errors and omissions that fall within its criteria, fixed evaluation steps and scope exclusions. Do not carry a penalty or reward from a different metric into this one. The same response can legitimately receive different scores for different metrics.

Select the original rubric band whose description matches the response. In the reason field, identify concrete metric-relevant strengths, errors or omissions and explain how they support that band. Do not invent a weakness merely to justify a lower score, and do not infer that a higher score is preferred. Use the original score range unchanged.

Do not deduct for verbosity, formatting, list structure or stylistic preferences unless the metric being scored explicitly makes that feature relevant. If a communication feature materially impairs this metric's task, identify the actual impairment rather than applying a general preference for shorter or differently formatted answers.

Accept semantically equivalent correct answers, faithful paraphrases, and useful conditional guidance or targeted clarifications when essential information is missing. Do not require the reference's exact phrasing, an explicit question form, or a particular list format when the response already conveys the necessary information.

Distinguish a factual contradiction established by supplied evidence from a claim that the evidence does not establish. Label the latter unverified rather than automatically false. Assess materiality and confidence under the current metric. Do not invent independent verification or treat the supporting context summary as a verbatim or infallible source.

Distinguish information genuinely required by the user's question and current metric from optional enrichment included in the reference answer. Missing required information may affect completeness; absence of an optional reference detail alone is not an error. Credit alternative correct content without requiring reference-word matching.

Apply all supplied fixed evaluation steps and scoring-band descriptions exactly as written. This clarification adds no evaluation steps, new criteria, score targets, weights, or scoring bands. Return only the requested score and explanation schema, with the score on the requested native scale; downstream normalization remains unchanged.



## Appendix B. Source integrity


| Artifact | SHA-256 |
|---|---|
| outputs/evaluations/grok-4.7_core_20261113_v2/all_results.jsonl | ba60887535aa9a5aa31872d0e0e05813c6e2348bb3e3204f35998bc1f4926e09 |
| outputs/evaluations/grok-4.7_core_20261113_v2/attempts.jsonl | 1f6fe1a15a1e13deb4b8571265788ad8e1d22a5a8392588ae419d2c817b20fb3 |
| outputs/evaluations/grok-4.7_core_20261113_v2/full_run_summary.json | 01e9bbee08e128c60a92e30c976da8af5f829774363a605b9633c9e19c91e6d8 |
| outputs/evaluations/grok-4.7_core_20261113_v2/manifest.json | 94836693e63eb7684b45a8971ffd8e18488fd0d770a1d3062963035b3ca6e395 |
| outputs/evaluations/grok-4.7_quality_20261113_v2/all_results.jsonl | 359ebbf38db776d5b64a15ad591917157ee36ce2bc99f359eaaab0d8448a3b2e |
| outputs/evaluations/grok-4.7_quality_20261113_v2/attempts.jsonl | 9bb7eb1083b6272d51868d56a673339b4c0f1a68ef0a7797b30a7505e191f0de |
| outputs/evaluations/grok-4.7_quality_20261113_v2/full_run_summary.json | f45356098b08ccdfb2655de3ec23f1a8de262bf11a74ebaa1fa724fbdd1f5ec4 |
| outputs/evaluations/grok-4.7_quality_20261113_v2/manifest.json | 563bdb24737c50a38133314c6b79edad84efee7bcbcb9ce0da6eefb586524751 |
| outputs/evaluations/gpt-5.6-luna_core_20261113_v2/all_results.jsonl | 556b67ea684beebd7c4f3f752ed00dbd42991f9d3abd30df70c2bbe7391019e2 |
| outputs/evaluations/gpt-5.6-luna_quality_20261113_v2/all_results.jsonl | 2881843b9b33824af78910916d13b1c77f3e15330f3507b0a834eb59ba081d18 |
| outputs/evaluations/claude-sonnet-5.5_core_20261113_v2/all_results.jsonl | 1ca0abfdd366e66fbf61a4d807f87edb714fb818443405c802c350043ebed2c8 |
| outputs/evaluations/claude-sonnet-5.5_quality_20261113_v2/all_results.jsonl | 479a1d6b4b1ae10e48a65dab5f451d664ae0f0565573cbe5245148e9491772a8 |
| outputs/evaluations/gemini-4-carbon_core_20261113_v2/all_results.jsonl | 8dff55efbd9baed02b1d5c68e086a0ca64dd03dd468015d2b4c2186cf66031df |
| outputs/evaluations/gemini-4-carbon_quality_20261113_v2/all_results.jsonl | c50946914ea664a59eaa5cf81205d25800722a8964d4ad07183d4a831c0a3b19 |
| canadianness_756_four_models_judge_ready.jsonl | 239a8c1e82403e474cff6bd7c9a6b471db4392391bdc5aa77096b19a1bb08afe |
| config/final/2026-11-03-v1/metrics_final.json | bb9889807b7babc8feed6a97ddd0c12c0fa334627e5d295017167fbd0a767cb2 |
| config/general_answer_quality/2026-11-07-user-v1/metrics_extracted.json | 22acc150ba9d6d5f75b223bbfe5ac1bce0178168bb301dc01ae139199a8ab8cc |
| config/evaluator/scoring_interpretation_v2.txt | b55383b2393ce69bf67cbb27afa5270a9cedd89026862f730845d63d9733308c |
| outputs/queues/four_model_upload_20261113_v2/completion.json | 706ada4cec32c6ef97b0c3d38e8148f7499dcf0ce57fd45ba08c8a100848217e |
| scripts/report_grok_evaluation.py | 62b09cbcb331de0ce87c145cbc21706813bfd771b295cdeb948f27d2a10f6261 |
