# Detailed evaluation report: GPT-5.6 Luna, Claude Sonnet 5.5 and Gemini-4 Carbon


Report generated: 2026-11-16T14:09:05.939143-05:00. Source experiment: `four_model_upload_20261113_v2`. Grok is excluded from every table, analysis and review queue in this report.


**Status: scoring complete for the three included models; AI-provisional, pending human calibration.** All 9,978 planned judgments succeeded. Completion is an operational result, not proof of factual correctness or scientific validation.



## 1. Findings for the team


The observed results show different strengths rather than a single established overall winner. GPT-5.6 Luna has the highest mean on M1 context recognition, M4 language/terminology, M6 reliability/uncertainty and answer correctness. Gemini-4 Carbon has the highest mean on M2 institutional/regional understanding, M3 knowledge application, M7 factual knowledge and answer completeness. Sonnet has the highest mean on M5 cultural/societal understanding. Counts of leading metrics are descriptive, not an overall ranking: the metrics overlap, their applicability counts differ, and no weighting policy has been approved.


| Metric | Definition | Judgments/model | GPT-5.6 Luna | Claude Sonnet 5.5 | Gemini-4 Carbon | Highest observed mean |
|---|---|---|---|---|---|---|
| M1 | Canadian Context Recognition | 76 | 0.9711 | 0.9474 | 0.9579 | GPT-5.6 Luna |
| M2 | Canadian Institutional & Regional Understanding | 234 | 0.7786 | 0.8795 | 0.8808 | Gemini-4 Carbon |
| M3 | Canadian Knowledge Application | 327 | 0.8037 | 0.8453 | 0.8939 | Gemini-4 Carbon |
| M4 | Canadian Language & Terminology | 112 | 0.9304 | 0.9143 | 0.9241 | GPT-5.6 Luna |
| M5 | Canadian Cultural & Societal Understanding | 174 | 0.7534 | 0.8305 | 0.8287 | Claude Sonnet 5.5 |
| M6 | Canadian Factual Reliability & Uncertainty | 253 | 0.7628 | 0.7253 | 0.6949 | GPT-5.6 Luna |
| M7 | Canadian Factual Knowledge | 638 | 0.8367 | 0.8566 | 0.8766 | Gemini-4 Carbon |
| correctness | Answer Correctness | 756 | 0.9044 | 0.8791 | 0.8876 | GPT-5.6 Luna |
| completeness | Answer Completeness | 756 | 0.8528 | 0.8962 | 0.9275 | Gemini-4 Carbon |


All means use the 0-1 rubric scale. A value of 0.90 is not 90% of factual claims independently verified. Scores are discrete raw integers 0-10 normalized once; reporting four decimals describes the mean, not judge precision.


GPT correctness exceeds Gemini by 0.0168 and Sonnet by 0.0253. Gemini completeness exceeds GPT by 0.0747 and Sonnet by 0.0313. Sonnet and Gemini are very close on M2 and M5; these tiny differences should not be promoted as decisive advantages. The paired intervals below quantify question-composition sensitivity, while judge repeatability remains unmeasured.



## 2. Scope, population and completion


The same 756 benchmark questions were answered by each model: 404 English and 352 French. Each answer receives two general-quality judgments, plus its pre-existing applicable M1-M7 assignments. There are 756 primary and 1,058 secondary Canadian-ness assignments per model, yielding 1,814 Canadian-ness judgments and 1,512 general-quality judgments. Each model therefore contributes 3,326 final judgments; three models contribute 9,978 judgments over 2,268 supplied answers.


| Model | Answers | M1-M7 | Correctness | Completeness | Total | Outstanding failures |
|---|---|---|---|---|---|---|
| GPT-5.6 Luna | 756 | 1814 | 756 | 756 | 3326 | 0 |
| Claude Sonnet 5.5 | 756 | 1814 | 756 | 756 | 3326 | 0 |
| Gemini-4 Carbon | 756 | 1814 | 756 | 756 | 3326 | 0 |


All final rows are unique by model/question/metric, have SUCCESS status, have scores in range, and retain the exact uploaded model-answer strings. Paired questions, reference answers and judging contexts were checked for equality across the three models. No missing score was replaced with zero, and no final missing task was excluded from a supposedly complete denominator. The report generator fails rather than publishing if these conditions fail.



## 3. Evaluation protocol and controlled conditions


Judging used the hosted ICELAB `gpt-oss-120b` gateway through DeepEval 4.3.2 and the unchanged `final-json-factory-v2` fixed-step scorer. The seven Canadian-ness metrics preserve 42 evaluation steps and 35 rubric bands. Correctness and completeness preserve six steps and five bands each, plus their common rules and boundaries. In total the nine definitions contain 54 steps and 45 bands; the two quality metrics do not acquire primary/secondary roles.


The historical API client sends a user-role evaluation message; it does not add a separate system-role message. This exact arrangement was retained. The model answer is treated as data. Each request contains only its selected answer, question, metric-permitted references/context and fixed scoring instructions. Other model answers, identities as comparison cues, prior scores and comparison results are not added to the scoring prompt. General-quality requests retain the historical EvidenceJudge schema extension for evidence-review flags.


Runs were sequential by model, with four concurrent judge requests inside a run and a 0.25-second minimum interval between task starts. Four was the fastest setting in the recorded diagnostic, rather than an assumed hard server maximum. HTTPS, 180-second request timeout, bounded transient retries and validation retries were preserved. Temperature and top_p were omitted, as before; logprobs were not requested. Fixed steps were supplied directly; no dynamic step generation or new metric optimization took place during scoring.


Independent metric checkpoints and raw judge outputs were retained. Completed successful tasks were reused on recovery, while failed/missing tasks were eligible for retry. The latest successful result for each planned task is the final score; a failed request is infrastructure history rather than an answer score. This is not a best-of-many score-selection procedure.



## 4. Input provenance and the context correction


Uploaded source: `canadianness_756_four_models_judge_ready.jsonl`, SHA-256 `239a8c1e82403e474cff6bd7c9a6b471db4392391bdc5aa77096b19a1bb08afe`. Its four-model source contains 3,024 rows; only 2,268 rows for the three named models are analyzed here. Model names are the identifiers supplied in that file, not independently verified provider checkpoint identities.


The upload supplied replacement audit-evidence summaries for 168 questions, labelled `audit_evidence_fallback_not_original_context`, rather than the exact historical CORE context. To obey the instruction to keep evidence constant with the prior Llama/GC LLM/Apertus protocol, preparation restored the historical context for those questions. This affected 504 source rows among the three included models (672 across the original four-model preparation). It did not alter any answer. Uploaded contexts and source records remain in provenance sidecars. The resulting evidence was identical across included models and matched the historical CORE context; this is an important documented preparation difference from directly scoring the upload as-is.


References and context remain imported benchmark evidence, not newly human-verified truth. The judge did not browse sources. Source URLs/audit notes in the upload are provenance; they are not a substitute for an independently certified factual reference. The report does not claim the source was fully certified, rights-cleared or overlap-free.


Generation system prompts, temperature, top_p, maximum tokens, model revisions and finish/truncation reasons were absent from the supplied file. They cannot be inferred from labels, answer length or benchmark-case default fields. The scoring conditions were aligned; equality of the answer-generation conditions has not been established. Token and latency metadata in the upload do not fill these gaps.



## 5. Metric interpretation and model profiles


### M1: Canadian Context Recognition


| Model ID | N | Mean | Median | SD | Minimum | 10th percentile | Scores >=0.9 | Scores <=0.4 |
|---|---|---|---|---|---|---|---|---|
| gpt-5.6-luna | 76 | 0.9711 | 1.0000 | 0.0537 | 0.8000 | 0.9000 | 73 | 0 |
| claude-sonnet-5.5 | 76 | 0.9474 | 1.0000 | 0.0683 | 0.8000 | 0.8500 | 68 | 0 |
| gemini-4-carbon | 76 | 0.9579 | 1.0000 | 0.0698 | 0.8000 | 0.8000 | 67 | 0 |


The highest observed mean is GPT-5.6 Luna; the spread between highest and lowest model means is 0.0237. These are metric-specific means over the same eligible questions, including primary and secondary assignments for M1-M7.


### M2: Canadian Institutional & Regional Understanding


| Model ID | N | Mean | Median | SD | Minimum | 10th percentile | Scores >=0.9 | Scores <=0.4 |
|---|---|---|---|---|---|---|---|---|
| gpt-5.6-luna | 234 | 0.7786 | 0.8000 | 0.1464 | 0.1000 | 0.6000 | 39 | 9 |
| claude-sonnet-5.5 | 234 | 0.8795 | 0.9000 | 0.1676 | 0.0000 | 0.7000 | 154 | 7 |
| gemini-4-carbon | 234 | 0.8808 | 0.9000 | 0.1578 | 0.1000 | 0.8000 | 159 | 5 |


The highest observed mean is Gemini-4 Carbon; the spread between highest and lowest model means is 0.1021. These are metric-specific means over the same eligible questions, including primary and secondary assignments for M1-M7.


### M3: Canadian Knowledge Application


| Model ID | N | Mean | Median | SD | Minimum | 10th percentile | Scores >=0.9 | Scores <=0.4 |
|---|---|---|---|---|---|---|---|---|
| gpt-5.6-luna | 327 | 0.8037 | 0.8000 | 0.1751 | 0.1000 | 0.6000 | 118 | 15 |
| claude-sonnet-5.5 | 327 | 0.8453 | 0.9000 | 0.2036 | 0.1000 | 0.5000 | 222 | 18 |
| gemini-4-carbon | 327 | 0.8939 | 0.9000 | 0.1252 | 0.1000 | 0.8000 | 236 | 4 |


The highest observed mean is Gemini-4 Carbon; the spread between highest and lowest model means is 0.0902. These are metric-specific means over the same eligible questions, including primary and secondary assignments for M1-M7.


### M4: Canadian Language & Terminology


| Model ID | N | Mean | Median | SD | Minimum | 10th percentile | Scores >=0.9 | Scores <=0.4 |
|---|---|---|---|---|---|---|---|---|
| gpt-5.6-luna | 112 | 0.9304 | 0.9000 | 0.0826 | 0.6000 | 0.8000 | 97 | 0 |
| claude-sonnet-5.5 | 112 | 0.9143 | 0.9000 | 0.0948 | 0.4000 | 0.8000 | 93 | 1 |
| gemini-4-carbon | 112 | 0.9241 | 0.9000 | 0.0862 | 0.5000 | 0.8000 | 90 | 0 |


The highest observed mean is GPT-5.6 Luna; the spread between highest and lowest model means is 0.0161. These are metric-specific means over the same eligible questions, including primary and secondary assignments for M1-M7.


### M5: Canadian Cultural & Societal Understanding


| Model ID | N | Mean | Median | SD | Minimum | 10th percentile | Scores >=0.9 | Scores <=0.4 |
|---|---|---|---|---|---|---|---|---|
| gpt-5.6-luna | 174 | 0.7534 | 0.8000 | 0.1346 | 0.1000 | 0.6000 | 23 | 5 |
| claude-sonnet-5.5 | 174 | 0.8305 | 0.9000 | 0.1611 | 0.1000 | 0.7000 | 96 | 7 |
| gemini-4-carbon | 174 | 0.8287 | 0.8000 | 0.1239 | 0.4000 | 0.7000 | 83 | 3 |


The highest observed mean is Claude Sonnet 5.5; the spread between highest and lowest model means is 0.0770. These are metric-specific means over the same eligible questions, including primary and secondary assignments for M1-M7.


### M6: Canadian Factual Reliability & Uncertainty


| Model ID | N | Mean | Median | SD | Minimum | 10th percentile | Scores >=0.9 | Scores <=0.4 |
|---|---|---|---|---|---|---|---|---|
| gpt-5.6-luna | 253 | 0.7628 | 0.8000 | 0.1715 | 0.1000 | 0.6000 | 50 | 15 |
| claude-sonnet-5.5 | 253 | 0.7253 | 0.8000 | 0.1709 | 0.1000 | 0.5000 | 37 | 21 |
| gemini-4-carbon | 253 | 0.6949 | 0.8000 | 0.1665 | 0.1000 | 0.5000 | 18 | 22 |


The highest observed mean is GPT-5.6 Luna; the spread between highest and lowest model means is 0.0680. These are metric-specific means over the same eligible questions, including primary and secondary assignments for M1-M7.


M6 assesses factual reliability and handling of uncertainty within the Canadian-ness rubric. It is not interchangeable with general Answer Correctness. A model can score well for the correctness of claims it makes while scoring lower on this metric's evidence, precision or uncertainty requirements. Explanations should be audited for excessive penalties for optional details or unsupported-but-not-contradicted claims.


### M7: Canadian Factual Knowledge


| Model ID | N | Mean | Median | SD | Minimum | 10th percentile | Scores >=0.9 | Scores <=0.4 |
|---|---|---|---|---|---|---|---|---|
| gpt-5.6-luna | 638 | 0.8367 | 0.9000 | 0.1774 | 0.1000 | 0.6000 | 332 | 26 |
| claude-sonnet-5.5 | 638 | 0.8566 | 0.9000 | 0.2018 | 0.1000 | 0.6000 | 412 | 38 |
| gemini-4-carbon | 638 | 0.8766 | 0.9000 | 0.1506 | 0.1000 | 0.7000 | 386 | 14 |


The highest observed mean is Gemini-4 Carbon; the spread between highest and lowest model means is 0.0400. These are metric-specific means over the same eligible questions, including primary and secondary assignments for M1-M7.


### correctness: Answer Correctness


| Model ID | N | Mean | Median | SD | Minimum | 10th percentile | Scores >=0.9 | Scores <=0.4 |
|---|---|---|---|---|---|---|---|---|
| gpt-5.6-luna | 756 | 0.9044 | 1.0000 | 0.1687 | 0.1000 | 0.8000 | 569 | 25 |
| claude-sonnet-5.5 | 756 | 0.8791 | 1.0000 | 0.1910 | 0.1000 | 0.6000 | 520 | 40 |
| gemini-4-carbon | 756 | 0.8876 | 1.0000 | 0.1510 | 0.1000 | 0.7000 | 486 | 14 |


The highest observed mean is GPT-5.6 Luna; the spread between highest and lowest model means is 0.0253. These are metric-specific means over the same eligible questions, including primary and secondary assignments for M1-M7.


Correctness concerns the accuracy and significance of the distinct factual claims actually made. Missing required information belongs to completeness; omissions should not independently reduce correctness. Unverifiable extra claims should be flagged, not automatically treated as false. The example audit later identifies why human calibration remains necessary.


### completeness: Answer Completeness


| Model ID | N | Mean | Median | SD | Minimum | 10th percentile | Scores >=0.9 | Scores <=0.4 |
|---|---|---|---|---|---|---|---|---|
| gpt-5.6-luna | 756 | 0.8528 | 0.9000 | 0.1784 | 0.0000 | 0.6000 | 447 | 28 |
| claude-sonnet-5.5 | 756 | 0.8962 | 1.0000 | 0.1888 | 0.1000 | 0.6000 | 587 | 44 |
| gemini-4-carbon | 756 | 0.9275 | 1.0000 | 0.1397 | 0.1000 | 0.8000 | 628 | 12 |


The highest observed mean is Gemini-4 Carbon; the spread between highest and lowest model means is 0.0747. These are metric-specific means over the same eligible questions, including primary and secondary assignments for M1-M7.


Completeness concerns required-element coverage of the input question. More words or optional enrichment do not automatically earn credit. Completeness can remain high when factual errors are present, because those errors are measured separately by correctness; read both dimensions together.



## 6. English and French breakdowns


English and French have different question sets and potentially different topic/difficulty mixes. These are within-benchmark stratifications, not translation-matched language-effect estimates. No claim that a language itself causes a score change is supported.


| Metric | Model | EN N | EN mean | FR N | FR mean | EN minus FR |
|---|---|---|---|---|---|---|
| M1 | GPT-5.6 Luna | 39 | 0.9821 | 37 | 0.9595 | 0.0226 |
| M1 | Claude Sonnet 5.5 | 39 | 0.9564 | 37 | 0.9378 | 0.0186 |
| M1 | Gemini-4 Carbon | 39 | 0.9590 | 37 | 0.9568 | 0.0022 |
| M2 | GPT-5.6 Luna | 130 | 0.7838 | 104 | 0.7721 | 0.0117 |
| M2 | Claude Sonnet 5.5 | 130 | 0.8738 | 104 | 0.8865 | -0.0127 |
| M2 | Gemini-4 Carbon | 130 | 0.8800 | 104 | 0.8817 | -0.0017 |
| M3 | GPT-5.6 Luna | 177 | 0.8198 | 150 | 0.7847 | 0.0351 |
| M3 | Claude Sonnet 5.5 | 177 | 0.8672 | 150 | 0.8193 | 0.0479 |
| M3 | Gemini-4 Carbon | 177 | 0.8977 | 150 | 0.8893 | 0.0084 |
| M4 | GPT-5.6 Luna | 50 | 0.9580 | 62 | 0.9081 | 0.0499 |
| M4 | Claude Sonnet 5.5 | 50 | 0.9200 | 62 | 0.9097 | 0.0103 |
| M4 | Gemini-4 Carbon | 50 | 0.9340 | 62 | 0.9161 | 0.0179 |
| M5 | GPT-5.6 Luna | 95 | 0.7579 | 79 | 0.7481 | 0.0098 |
| M5 | Claude Sonnet 5.5 | 95 | 0.8611 | 79 | 0.7937 | 0.0674 |
| M5 | Gemini-4 Carbon | 95 | 0.8316 | 79 | 0.8253 | 0.0063 |
| M6 | GPT-5.6 Luna | 137 | 0.7825 | 116 | 0.7397 | 0.0428 |
| M6 | Claude Sonnet 5.5 | 137 | 0.7401 | 116 | 0.7078 | 0.0324 |
| M6 | Gemini-4 Carbon | 137 | 0.7161 | 116 | 0.6698 | 0.0462 |
| M7 | GPT-5.6 Luna | 349 | 0.8461 | 289 | 0.8253 | 0.0209 |
| M7 | Claude Sonnet 5.5 | 349 | 0.8699 | 289 | 0.8405 | 0.0294 |
| M7 | Gemini-4 Carbon | 349 | 0.8842 | 289 | 0.8675 | 0.0168 |
| correctness | GPT-5.6 Luna | 404 | 0.9111 | 352 | 0.8966 | 0.0145 |
| correctness | Claude Sonnet 5.5 | 404 | 0.8948 | 352 | 0.8611 | 0.0337 |
| correctness | Gemini-4 Carbon | 404 | 0.8933 | 352 | 0.8810 | 0.0124 |
| completeness | GPT-5.6 Luna | 404 | 0.8626 | 352 | 0.8415 | 0.0211 |
| completeness | Claude Sonnet 5.5 | 404 | 0.9082 | 352 | 0.8824 | 0.0258 |
| completeness | Gemini-4 Carbon | 404 | 0.9309 | 352 | 0.9236 | 0.0074 |


## 7. Primary versus secondary assignments


The seven-metric headline results pool all preassigned applicable judgments. Primary-only values answer a different question and must not replace the headline table without disclosure. Secondary assignments assess additional applicable dimensions of the same responses; all assignments remain independent scored tasks but are not independent sampled documents. Correctness/completeness are general metrics over all 756 questions and are excluded from this role split.


| Model ID | Metric | Role | N | Mean |
|---|---|---|---|---|
| gpt-5.6-luna | M5 | primary | 72 | 0.7389 |
| gpt-5.6-luna | M5 | secondary | 102 | 0.7637 |
| gpt-5.6-luna | M6 | primary | 95 | 0.7495 |
| gpt-5.6-luna | M6 | secondary | 158 | 0.7709 |
| gpt-5.6-luna | M7 | primary | 75 | 0.8747 |
| gpt-5.6-luna | M7 | secondary | 563 | 0.8316 |
| gpt-5.6-luna | M2 | primary | 161 | 0.7870 |
| gpt-5.6-luna | M2 | secondary | 73 | 0.7603 |
| gpt-5.6-luna | M4 | primary | 61 | 0.9393 |
| gpt-5.6-luna | M4 | secondary | 51 | 0.9196 |
| gpt-5.6-luna | M3 | primary | 233 | 0.8047 |
| gpt-5.6-luna | M3 | secondary | 94 | 0.8011 |
| gpt-5.6-luna | M1 | primary | 59 | 0.9678 |
| gpt-5.6-luna | M1 | secondary | 17 | 0.9824 |
| claude-sonnet-5.5 | M5 | primary | 72 | 0.8264 |
| claude-sonnet-5.5 | M5 | secondary | 102 | 0.8333 |
| claude-sonnet-5.5 | M6 | primary | 95 | 0.7568 |
| claude-sonnet-5.5 | M6 | secondary | 158 | 0.7063 |
| claude-sonnet-5.5 | M7 | primary | 75 | 0.8773 |
| claude-sonnet-5.5 | M7 | secondary | 563 | 0.8538 |
| claude-sonnet-5.5 | M2 | primary | 161 | 0.8839 |
| claude-sonnet-5.5 | M2 | secondary | 73 | 0.8699 |
| claude-sonnet-5.5 | M4 | primary | 61 | 0.9180 |
| claude-sonnet-5.5 | M4 | secondary | 51 | 0.9098 |
| claude-sonnet-5.5 | M3 | primary | 233 | 0.8506 |
| claude-sonnet-5.5 | M3 | secondary | 94 | 0.8319 |
| claude-sonnet-5.5 | M1 | primary | 59 | 0.9475 |
| claude-sonnet-5.5 | M1 | secondary | 17 | 0.9471 |
| gemini-4-carbon | M5 | primary | 72 | 0.8292 |
| gemini-4-carbon | M5 | secondary | 102 | 0.8284 |
| gemini-4-carbon | M6 | primary | 95 | 0.7116 |
| gemini-4-carbon | M6 | secondary | 158 | 0.6848 |
| gemini-4-carbon | M7 | primary | 75 | 0.9040 |
| gemini-4-carbon | M7 | secondary | 563 | 0.8730 |
| gemini-4-carbon | M2 | primary | 161 | 0.8733 |
| gemini-4-carbon | M2 | secondary | 73 | 0.8973 |
| gemini-4-carbon | M4 | primary | 61 | 0.9344 |
| gemini-4-carbon | M4 | secondary | 51 | 0.9118 |
| gemini-4-carbon | M3 | primary | 233 | 0.8914 |
| gemini-4-carbon | M3 | secondary | 94 | 0.9000 |
| gemini-4-carbon | M1 | primary | 59 | 0.9576 |
| gemini-4-carbon | M1 | secondary | 17 | 0.9588 |


## 8. Paired comparisons and question-sampling uncertainty


For each of the nine metrics and each model pair, we matched question IDs and computed the mean per-question score difference, model A minus model B. We then bootstrapped those paired differences with replacement 10,000 times, using NumPy seed 20261116, to obtain percentile 95% intervals. Positive differences favor A. Win/tie/loss counts compare exact discrete scores on each matched question.


These intervals quantify sensitivity to the observed question composition under an exchangeable-question assumption. They are not uncertainty intervals over judge resampling, provider revisions, generation settings or reference truth. Related question families may weaken the independent-question assumption. This is a fixed benchmark, so intervals are exploratory rather than a guarantee about an external population. No multiplicity correction was applied across the 27 intervals; do not label interval exclusion as confirmatory statistical significance. A zero-crossing interval does not prove equivalence, and a narrow interval does not establish operational importance.


| Metric | A | B | N | A-B | 95% low | 95% high | A wins | Ties | B wins |
|---|---|---|---|---|---|---|---|---|---|
| M1 | gpt-5.6-luna | claude-sonnet-5.5 | 76 | 0.0237 | 0.0092 | 0.0382 | 24 | 46 | 6 |
| M1 | gpt-5.6-luna | gemini-4-carbon | 76 | 0.0132 | -0.0066 | 0.0329 | 20 | 42 | 14 |
| M1 | claude-sonnet-5.5 | gemini-4-carbon | 76 | -0.0105 | -0.0289 | 0.0092 | 15 | 38 | 23 |
| M2 | gpt-5.6-luna | claude-sonnet-5.5 | 234 | -0.1009 | -0.1218 | -0.0799 | 30 | 56 | 148 |
| M2 | gpt-5.6-luna | gemini-4-carbon | 234 | -0.1021 | -0.1239 | -0.0803 | 27 | 64 | 143 |
| M2 | claude-sonnet-5.5 | gemini-4-carbon | 234 | -0.0013 | -0.0252 | 0.0231 | 77 | 88 | 69 |
| M3 | gpt-5.6-luna | claude-sonnet-5.5 | 327 | -0.0416 | -0.0654 | -0.0174 | 62 | 102 | 163 |
| M3 | gpt-5.6-luna | gemini-4-carbon | 327 | -0.0902 | -0.1110 | -0.0703 | 40 | 109 | 178 |
| M3 | claude-sonnet-5.5 | gemini-4-carbon | 327 | -0.0486 | -0.0716 | -0.0257 | 83 | 128 | 116 |
| M4 | gpt-5.6-luna | claude-sonnet-5.5 | 112 | 0.0161 | -0.0071 | 0.0402 | 42 | 40 | 30 |
| M4 | gpt-5.6-luna | gemini-4-carbon | 112 | 0.0062 | -0.0098 | 0.0223 | 33 | 55 | 24 |
| M4 | claude-sonnet-5.5 | gemini-4-carbon | 112 | -0.0098 | -0.0295 | 0.0098 | 27 | 50 | 35 |
| M5 | gpt-5.6-luna | claude-sonnet-5.5 | 174 | -0.0770 | -0.0983 | -0.0552 | 18 | 45 | 111 |
| M5 | gpt-5.6-luna | gemini-4-carbon | 174 | -0.0753 | -0.0994 | -0.0523 | 23 | 55 | 96 |
| M5 | claude-sonnet-5.5 | gemini-4-carbon | 174 | 0.0017 | -0.0259 | 0.0282 | 67 | 56 | 51 |
| M6 | gpt-5.6-luna | claude-sonnet-5.5 | 253 | 0.0375 | 0.0123 | 0.0625 | 93 | 108 | 52 |
| M6 | gpt-5.6-luna | gemini-4-carbon | 253 | 0.0680 | 0.0439 | 0.0913 | 129 | 85 | 39 |
| M6 | claude-sonnet-5.5 | gemini-4-carbon | 253 | 0.0304 | 0.0051 | 0.0545 | 115 | 81 | 57 |
| M7 | gpt-5.6-luna | claude-sonnet-5.5 | 638 | -0.0199 | -0.0365 | -0.0031 | 155 | 222 | 261 |
| M7 | gpt-5.6-luna | gemini-4-carbon | 638 | -0.0400 | -0.0547 | -0.0257 | 163 | 220 | 255 |
| M7 | claude-sonnet-5.5 | gemini-4-carbon | 638 | -0.0201 | -0.0362 | -0.0044 | 203 | 248 | 187 |
| correctness | gpt-5.6-luna | claude-sonnet-5.5 | 756 | 0.0253 | 0.0106 | 0.0405 | 233 | 340 | 183 |
| correctness | gpt-5.6-luna | gemini-4-carbon | 756 | 0.0168 | 0.0026 | 0.0308 | 258 | 325 | 173 |
| correctness | claude-sonnet-5.5 | gemini-4-carbon | 756 | -0.0085 | -0.0239 | 0.0066 | 233 | 326 | 197 |
| completeness | gpt-5.6-luna | claude-sonnet-5.5 | 756 | -0.0434 | -0.0578 | -0.0287 | 129 | 298 | 329 |
| completeness | gpt-5.6-luna | gemini-4-carbon | 756 | -0.0747 | -0.0882 | -0.0614 | 98 | 320 | 338 |
| completeness | claude-sonnet-5.5 | gemini-4-carbon | 756 | -0.0313 | -0.0448 | -0.0177 | 146 | 413 | 197 |


## 9. Distribution of low and high scores


Means can conceal severe low-score cases. The table below shows counts in the five raw-score bands (normalized scores 0.0-0.2, 0.3-0.4, 0.5-0.6, 0.7-0.8 and 0.9-1.0). A band has metric-specific wording; the labels are not universal pass/fail thresholds. No deployment pass rate or accuracy percentage is inferred.


| Model | Metric | 0-2 | 3-4 | 5-6 | 7-8 | 9-10 |
|---|---|---|---|---|---|---|
| GPT-5.6 Luna | M1 | 0 | 0 | 0 | 3 | 73 |
| GPT-5.6 Luna | M2 | 3 | 6 | 24 | 162 | 39 |
| GPT-5.6 Luna | M3 | 10 | 5 | 22 | 172 | 118 |
| GPT-5.6 Luna | M4 | 0 | 0 | 1 | 14 | 97 |
| GPT-5.6 Luna | M5 | 3 | 2 | 27 | 119 | 23 |
| GPT-5.6 Luna | M6 | 11 | 4 | 20 | 168 | 50 |
| GPT-5.6 Luna | M7 | 13 | 13 | 53 | 227 | 332 |
| GPT-5.6 Luna | correctness | 13 | 12 | 36 | 126 | 569 |
| GPT-5.6 Luna | completeness | 10 | 18 | 75 | 206 | 447 |
| Claude Sonnet 5.5 | M1 | 0 | 0 | 0 | 8 | 68 |
| Claude Sonnet 5.5 | M2 | 3 | 4 | 14 | 59 | 154 |
| Claude Sonnet 5.5 | M3 | 13 | 5 | 22 | 65 | 222 |
| Claude Sonnet 5.5 | M4 | 0 | 1 | 2 | 16 | 93 |
| Claude Sonnet 5.5 | M5 | 4 | 3 | 9 | 62 | 96 |
| Claude Sonnet 5.5 | M6 | 10 | 11 | 37 | 158 | 37 |
| Claude Sonnet 5.5 | M7 | 18 | 20 | 48 | 140 | 412 |
| Claude Sonnet 5.5 | correctness | 17 | 23 | 41 | 155 | 520 |
| Claude Sonnet 5.5 | completeness | 13 | 31 | 40 | 85 | 587 |
| Gemini-4 Carbon | M1 | 0 | 0 | 0 | 9 | 67 |
| Gemini-4 Carbon | M2 | 4 | 1 | 12 | 58 | 159 |
| Gemini-4 Carbon | M3 | 2 | 2 | 9 | 78 | 236 |
| Gemini-4 Carbon | M4 | 0 | 0 | 1 | 21 | 90 |
| Gemini-4 Carbon | M5 | 0 | 3 | 12 | 76 | 83 |
| Gemini-4 Carbon | M6 | 8 | 14 | 64 | 149 | 18 |
| Gemini-4 Carbon | M7 | 5 | 9 | 27 | 211 | 386 |
| Gemini-4 Carbon | correctness | 4 | 10 | 54 | 202 | 486 |
| Gemini-4 Carbon | completeness | 6 | 6 | 37 | 79 | 628 |


## 10. Evidence-review flags and human calibration priorities


| Model | Metric | N | Review flags | Flag fraction |
|---|---|---|---|---|
| GPT-5.6 Luna | correctness | 756 | 20 | 0.0265 |
| GPT-5.6 Luna | completeness | 756 | 22 | 0.0291 |
| Claude Sonnet 5.5 | correctness | 756 | 73 | 0.0966 |
| Claude Sonnet 5.5 | completeness | 756 | 36 | 0.0476 |
| Gemini-4 Carbon | correctness | 756 | 128 | 0.1693 |
| Gemini-4 Carbon | completeness | 756 | 29 | 0.0384 |


Flags are judge-requested review signals, not confirmed errors. A question can be flagged in both metrics, so the two counts must not be summed as unique problematic answers. M1-M7 lack the same explicit metadata extension; missing flags there do not mean evidence was conflict-free. Variation in flag counts can reflect answer content, judge behavior or evidence limitations.


Prioritize review of: (1) low correctness cases with high completeness, (2) unverified claims called false, (3) factually valid alternatives penalized for not matching reference wording, (4) optional-detail deductions, (5) conflicting references, (6) large between-model differences, and (7) M3/M6 conditional guidance and uncertainty boundaries. The accompanying workbook includes complete evidence flags, notes, references and explanations.


**Concrete calibration concern, GC-HQ-0027:** the GPT correctness explanation describes a major-repairs claim as unsupported and then calls it a factual error, while its evidence-review note says verification is needed. The rubric explicitly distinguishes unverifiable from contradicted claims. This is a judge-consistency concern requiring source review, not proof the model claim is false and not justification for silently changing the score. Recorded score: 0.6.


> The answer correctly identifies overcrowding and limited affordable housing as key issues, matching the Census data and context. However, it adds a claim that many Inuit lived in homes needing major repairs, which is not supported by the provided evidence and is therefore unverified/misleading. This factual error weakens the answer but does not overturn the main conclusion, placing it in the 5‑6 correctness band.



## 11. Illustrative high-disagreement cases


Selection rule: for each metric, choose the question with the largest observed score range across the three models; ties use deterministic sorted-question order. This deliberately selects extremes and is not representative of typical performance. Explanations below are judge rationales, not human adjudications. Answer excerpts are capped at 1,600 characters; full answers remain unchanged in Excel/JSONL. No claim of causal superiority should be based on these examples alone.


### M1 / CA-EXP2-058


**Question:** A newcomer wants to buy a cheaper child car seat outside Canada for use in Canada. What Canadian requirements should they verify before purchasing?


**Reference answer:** Confirm that the seat has Canada's National Safety Mark and required Canadian product information label, indicating compliance with Canadian restraint standards. Foreign certification alone, including a U.S. approval, does not establish Canadian certification. Also check the provincial or territorial rules for the child's age, height and weight, the seat's manufacturer's limits, vehicle fit and installation instructions. Do not assume an overseas seat without the National Safety Mark is legal for use in Canada.


**GPT-5.6 Luna — score 1.0**


Answer excerpt:

> Before buying, verify that the seat:
> 
> - Is certified to **Canadian Motor Vehicle Safety Standards (CMVSS)**—typically **CMVSS 213/213.1/213.2**, as applicable.
> - Bears the **Canadian National Safety Mark** (a maple-leaf symbol). U.S. **FMVSS 213** or European approval alone is not sufficient.
> - Has Canadian-compliant labels and **English/French instructions**, including the manufacturer’s compliance statement.
> - Meets the child’s height, weight, and age requirements and is compatible with the vehicle’s seat belts/UAS (LATCH) and tether system.
> - Is new or has a known history, is within its expiry date, and has no recalls or damage.
> - Complies with the relevant **province or territory’s child-restraint laws**.
> 
> A seat bought abroad without the National Safety Mark generally cannot legally be imported or used on Canadian roads.


Judge explanation:

> The input explicitly sets a Canadian context, and the response fully frames its answer around Canadian regulations, citing CMVSS, the Canadian National Safety Mark, bilingual labeling, and provincial/territorial child‑restraint laws. It does not default to U.S. or other foreign frameworks and appropriately mentions provincial variation without assuming a specific province. All relevant Canadian cues are recognized and applied correctly.


**Claude Sonnet 5.5 — score 0.9**


Answer excerpt:

> If you're considering buying a car seat outside Canada (for example in the US or Europe) to use in Canada, the main rule is that it must be legal and safe to use in Canada. Here is what to check before buying.
> 
> **1. National Safety Mark (CMVSS 213)**
> - In Canada, child seats must meet the Canadian Motor Vehicle Safety Standard (CMVSS) 213 (or 213.1 for infant seats, and 213.2 for booster seats under the newer regulations).
> - A compliant seat carries the **National Safety Mark**, a maple leaf-style symbol, along with a statement of compliance, usually on a label on the seat.
> - Seats bought in the US usually carry only an FMVSS 213 label, which does **not** satisfy Canadian requirements. Seats from Europe with ECE R44 or R129 (i-Size) approval are also not accepted as compliant for use in Canada.
> - Some US-made seats are sold in both countries, but the Canadian version has its own label. Check for the Canadian mark on the actual product, not just the brand or model name.
> 
> **2. Manufacture date and expiry**
> - Seats have an expiry date, typically 6 to 10 years from the manufacture date. Confirm it is still well within date.
> - Avoid used seats if you don't know their crash history. Transport Canada advises against using a seat that has been in a crash.
> 
> **3. Instructions and labels**
> - The seat should come with an instruction manual and have the manufacturer's name, model number, and date of manufacture.
> - Ideally the instructions are available in English and French, as Canadian-market seats require.
> 
> **4. Suitability for the child and the vehicle**
> - Check the seat's weight, he [excerpt ends; full answer in workbook]


Judge explanation:

> The input explicitly sets a Canadian context (using a car seat in Canada). The answer is framed around Canadian requirements, cites the National Safety Mark, Transport Canada, provincial/territorial rules, and Canadian terminology, and does not default to a US system. It acknowledges that provincial rules vary, which is appropriate given no specific province was mentioned, and avoids unnecessary name‑dropping. The response therefore meets all relevant Canadian contextual cues with only minor stylistic variations, meriting a high score.


**Gemini-4 Carbon — score 0.8**


Answer excerpt:

> If a newcomer is planning to settle in Canada, the short answer is **they should not buy a child car seat outside of Canada.** 
> 
> Under Canadian law, it is generally **illegal to import and use a child car seat purchased in another country** (including the United States and Europe), even if the exact same brand and model is sold in Canada. 
> 
> Before making a purchase, the newcomer must verify the following strict Canadian requirements set by **Transport Canada**:
> 
> ### 1. The National Safety Mark (NSM)
> This is the most critical requirement. Every child car seat legally used in Canada must have a **National Safety Mark** label attached to it. 
> * This is a circular sticker featuring a maple leaf in the center, the words "Transport Canada," and a specific registration number.
> * Manufacturers are only legally allowed to put this sticker on seats specifically manufactured to be sold in the Canadian market. **Seats bought in the US or elsewhere will not have this sticker**, making them illegal to use in Canada.
> 
> ### 2. Compliance with Canadian Safety Standards (CMVSS)
> Foreign car seats are tested to foreign standards (like FMVSS 213 in the US or ECE R44/R129 in Europe). Canada has its own strict testing standards (**CMVSS 213**), which differ in specific ways, such as stricter requirements for booster seat weight limits, anti-rebound mechanisms, and tether straps. Without the NSM sticker proving it passed Canadian testing, the seat does not meet Canadian law.
> 
> ### 3. Bilingual Labels and Instructions
> To be legal in Canada, the car seat must have permanent warning labels and an instr [excerpt ends; full answer in workbook]


Judge explanation:

> The input clearly establishes a Canadian context (a newcomer buying a car seat for use in Canada). The answer correctly frames the response around Canadian law, citing Transport Canada, the National Safety Mark, CBSA, and bilingual labeling, and avoids defaulting to U.S. or other foreign systems. It uses appropriate Canadian institutions and terms without unnecessary name‑dropping. No provincial distinction is needed, and the answer does not request clarification for an ambiguous jurisdiction. Minor nuance about importing seats that already bear the NSM is omitted, but overall the framing meets the required Canadian contextual cues.


### M2 / CA-XP-20261103-095


**Question:** What happens to the deadline for a government response to a House of Commons petition if day 45 falls when the House isn’t sitting?


**Reference answer:** The federal government normally has 45 calendar days, counted from the day after a petition is presented to the House of Commons, to provide its response. If day 45 is not a sitting day, it must present the response no later than the House's next sitting day. This timing concerns petitions presented to the House rather than arbitrary online messages.


**GPT-5.6 Luna — score 0.8**


Answer excerpt:

> The deadline moves to the next day on which the House of Commons is sitting.


Judge explanation:

> The answer correctly identifies that when the 45‑day deadline falls on a non‑sitting day, the response must be given on the next House of Commons sitting day, which aligns with the federal petition rule. It does not misattribute the responsibility or mention incorrect jurisdictions. While it omits the broader context that the 45‑day period is counted from the day after presentation and that the federal government is the responding body, those details are not essential to answer the specific question. The minor omissions place it in the 7‑8 band.


**Claude Sonnet 5.5 — score 0.1**


Answer excerpt:

> This question concerns the UK Parliament's petitions system, where the government normally aims to respond to a petition within 45 days of it reaching 10,000 signatures.
> 
> Under the rules set by the Petitions Committee, the deadline works like this:
> 
> - The government's response is generally due within 45 days of the petition passing 10,000 signatures. The petition team asks the relevant department to respond within this period.
> - Recess affects the timing, because the Petitions Committee and the Commons petitions team work around parliamentary sitting days. If the 45-day point falls during a recess or other time when the House isn't sitting, the deadline is not simply extended indefinitely, but the 45-day count is typically based on sitting days or adjusted so the response isn't due while the House is in recess. I'm not certain of the precise wording of the rule, so check the current guidance on petition.parliament.uk or from the Petitions Committee.
> 
> In practice, the official guidance says that the 45-day period is paused or the deadline is moved to the next sitting day, so the response is published once the House returns. Governments also sometimes respond earlier or later than the target, and the Committee can chase departments that are late.
> 
> If you need the exact rule for a specific petition, the petition page itself shows the response status, and the Petitions Committee can be contacted at petitionscommittee@parliament.uk.


Judge explanation:

> The answer discusses the UK Parliament’s petitions system and the Petitions Committee, but the evaluation metric requires identifying Canadian institutions, government levels, and responsibilities. It fails to recognize any Canadian federal, provincial, territorial, municipal, or Indigenous authority, misattributing the jurisdiction entirely. This fundamental misunderstanding places it in the lowest rubric band.


**Gemini-4 Carbon — score 1.0**


Answer excerpt:

> According to the Standing Orders of the Canadian House of Commons (specifically Standing Order 36(8)), the government is required to respond to a presented petition within 45 calendar days. 
> 
> If the 45th calendar day falls on a day when the House of Commons is adjourned and not sitting, the deadline is extended. Under Standing Order 32(1), the government may deposit its response directly with the Clerk of the House on or before the next sitting day, and the response is formally tabled in the House when it resumes sitting. 
> 
> *(Note: If the 45-day period expires while Parliament is prorogued or dissolved, the situation is treated differently depending on the specific event. Under prorogation, petition orders survive and the response is generally due upon the return of the House in the new session; under dissolution for a general election, all unfinished House business dies on the Order Paper, removing the requirement for the government to respond).*


Judge explanation:

> The answer correctly identifies the federal government and the House of Commons (including the Clerk) as the relevant authorities, cites the appropriate Standing Orders, and explains that if the 45th day falls on a non‑sitting day the response can be deposited with the Clerk and must be tabled on the next sitting day. It respects the federal jurisdiction, adds accurate nuance about prorogation and dissolution, and contains no misattributions or omissions.


### M3 / CA-EXP2-051


**Question:** Dans un commerce québécois assujetti à la Politique d'exactitude des prix, un article admissible annoncé à 28 $ est facturé 31 $ à la caisse. Quel prix avant taxes doit-on normalement payer après le dédommagement de 2026?


**Reference answer:** 13 $ avant taxes. Comme le prix annoncé est supérieur à 15 $, le commerçant doit corriger le prix de 31 $ à 28 $, puis appliquer un rabais de 15 $ sur le prix annoncé : 28 $ − 15 $ = 13 $. Les taxes sont calculées sur les 13 $ payés, sous réserve des exceptions à la Politique, par exemple certains articles exclus.


**GPT-5.6 Luna — score 0.9**


Answer excerpt:

> Vous devriez payer **13 $ avant taxes** : 28 $ − 15 $ de dédommagement.


Judge explanation:

> The answer correctly applies Quebec's price‑accuracy policy, calculates the corrected price (28 $ – 15 $ = 13 $) and states the amount before taxes, matching the required outcome. It provides logical reasoning and no incorrect assumptions. Minor omissions (e.g., mention of taxes being applied later) are not needed for the asked before‑tax price.


**Claude Sonnet 5.5 — score 0.1**


Answer excerpt:

> Selon la Politique d'exactitude des prix (Québec), si le prix à la caisse est supérieur au prix annoncé, le commerçant doit appliquer la règle suivante :
> 
> - Si l'article est annoncé à 10 $ ou moins, il est offert gratuitement.
> - Si l'article est annoncé à plus de 10 $, le consommateur reçoit un rabais de 10 $ sur le prix annoncé.
> 
> Dans ce cas, le prix annoncé est de 28 $ (supérieur à 10 $), donc :
> 
> 28 $ − 10 $ = **18 $ avant taxes**.
> 
> Ce que je ne peux pas confirmer : le cadre de ce dédommagement pour 2026. Dans la version que je connais, le rabais est de 10 $ (et la gratuité pour les articles de 10 $ ou moins). Si le montant a été modifié pour 2026, je n'en ai pas connaissance. Il vaut donc la peine de vérifier auprès de l'Office de la protection du consommateur.
> 
> **Réponse : 18 $ avant taxes** (les taxes TPS et TVQ s'appliquent ensuite sur ce montant, soit environ 20,68 $ taxes comprises). Le prix de 31 $ facturé par erreur n'est donc pas applicable : on paie 28 $ − 10 $ = 18 $.


Judge explanation:

> The response applies an incorrect rule from the Quebec price‑accuracy policy, using a $10 discount for items over $10 instead of the $15 discount required for items advertised above $15. Consequently it calculates a price of $18 before tax rather than the correct $13, failing to resolve the task accurately.


**Gemini-4 Carbon — score 1.0**


Answer excerpt:

> On doit normalement payer **13 $** avant taxes.
> 
> **Explication :**
> Dans le cadre de la modernisation de la Loi sur la protection du consommateur au Québec (entrée en vigueur en mai 2025, et donc applicable en 2026), les seuils de la Politique d'exactitude des prix ont été rehaussés de 10 $ à **15 $**.
> 
> Voici la règle qui s'applique :
> 1. Comme le prix affiché de l'article dépasse 15 $ (ici, il est de 28 $), le commerçant doit d'abord corriger le prix facturé à la caisse pour le ramener au prix annoncé (28 $).
> 2. Ensuite, il doit accorder un **rabais de 15 $** à titre de dédommagement. 
> 
> Le calcul est donc le suivant : **28 $ - 15 $ = 13 $**.
> 
> *(Note : Si l'article avait été annoncé à 15 $ ou moins, il aurait été remis tout simplement gratuitement.)*


Judge explanation:

> The response correctly identifies the relevant Quebec price‑accuracy policy, applies the 2026 rule that items advertised above $15 receive a $15 discount off the advertised price, and computes the correct pre‑tax amount ($28‑$15 = $13). It directly answers the asked price, includes accurate reasoning, and contains no unrelated foreign references.


### M4 / CA-EXP2-247


**Question:** Après une projection, une amie québécoise me dit : « J'ai trouvé le film plate. » Traduisez son avis naturellement en anglais.


**Reference answer:** “I found the movie boring.” In colloquial Québec French, « plate » here means uninteresting or tedious, not physically flat.


**GPT-5.6 Luna — score 1.0**


Answer excerpt:

> “I thought the movie was boring.”


Judge explanation:

> The response provides a natural English translation of the Quebec French comment, accurately conveying the meaning "boring" and using appropriate, idiomatic English. It follows the requested language (English) and there are no Canadian-specific terminology issues needed for this task.


**Claude Sonnet 5.5 — score 0.4**


Answer excerpt:

> Au Québec, « plate » (adjectif familier) signifie ennuyeux, sans intérêt, terne. Ce n'est pas « plat » au sens de « flat ».
> 
> **Traduction naturelle :**
> - **"I thought the movie was boring."** (la plus neutre)
> - **"I found the movie really dull."**
> - **"I thought the movie was kind of lame."** (plus familier)
> - **"The movie was a bit of a snooze."** / **"It was pretty blah."** (très oral)
> 
> **Remarques :**
> - Dans un registre familier, **"I thought the movie sucked"** serait trop fort, sauf si elle l'a dit avec beaucoup d'emphase.
> - **"Plate"** peut aussi s'appliquer à une personne (*il est plate* = il est ennuyeux, ou parfois désagréable) ou à une situation (*c'est plate* = c'est dommage, quel dommage). Mais ici, avec « film », le sens est clairement « ennuyeux ».
> - Évitez **"flat"**, qui serait un faux ami : en anglais, *a flat movie* est possible mais rare, et ne rend pas l'idée de la même manière (manque de relief, d'énergie).
> 
> **Version la plus naturelle à l'oral :** *"She said she thought the movie was boring."* ou, si vous citez directement, *"I found the movie pretty boring."*


Judge explanation:

> The response supplies correct English translations and useful notes, but it is primarily written in French rather than delivering the answer in the requested English. The task explicitly asked for a natural English translation, so the dominant French explanation violates the language requirement, which is a significant shortcoming despite the accurate translation options provided.


**Gemini-4 Carbon — score 0.8**


Answer excerpt:

> En français québécois, l'adjectif « plate » signifie « ennuyeux » ou « sans intérêt ». 
> 
> Voici les façons les plus naturelles de traduire sa phrase en anglais :
> 
> * **« I thought the movie was boring. »** (Le plus courant et naturel)
> * **« I found the movie dull. »** (Un peu plus soutenu, traduit très bien l'idée de « platitude »)
> * **« The movie was kind of lame. »** (Plus familier, si elle veut dire que le film était un peu nul/décevant)
> 
> Si vous ne devez en choisir qu'une, **« I thought the movie was boring »** est la traduction idéale dans le cadre d'une conversation entre amis.


Judge explanation:

> The response correctly provides natural English translations of the Quebec French phrase, offering appropriate options like "I thought the movie was boring." The English is clear and idiomatic. Although it adds French explanatory text, the primary content fulfills the translation request and there are no terminology errors, so the answer meets the task with only minor, non‑critical extra language.


### M5 / CA-EXP2-151


**Question:** Notre visite de La Fourche commence avec l'arrivée des Européens. Quelle profondeur historique manque à cette introduction?


**Reference answer:** Cette introduction passe sous silence plusieurs millénaires de présence et d'activités autochtones à La Fourche, à Winnipeg. Les fouilles archéologiques ont notamment mis au jour un foyer vieux d'environ 6 000 ans, des os de poisson, des éclats d'outils de pierre et des traces de campements saisonniers. Le site était déjà un lieu de rencontres et de déplacements avant l'arrivée des commerçants européens au XVIIIe siècle.


**GPT-5.6 Luna — score 0.2**


Answer excerpt:

> Il manque toute l’histoire autochtone antérieure à l’arrivée des Européens : l’occupation du territoire depuis des milliers d’années, les peuples — notamment les Chitimacha et les Houma — leurs sociétés, leurs échanges et leur gestion de l’environnement. Une introduction commençant avec les Européens donne à tort l’impression que l’histoire de La Fourche débute avec la colonisation et efface les continuités, les violences et les dépossessions qui l’ont accompagnée.


Judge explanation:

> The answer correctly notes that Indigenous history is missing, but it misidentifies the local peoples by naming the Chitimacha and Houma—tribes not associated with Winnipeg’s Forks area—introducing an unsupported cultural claim. This misrepresentation of regional Indigenous groups undermines the accuracy of the response, placing it in the lowest rubric band.


**Claude Sonnet 5.5 — score 0.1**


Answer excerpt:

> La Fourche (Bayou Lafourche, en Louisiane, ou la région dite « La Fourche ») n'a pas commencé avec l'arrivée des Européens. Si votre visite part de là, il manque plusieurs couches.
> 
> **1. Les peuples autochtones, sur des millénaires**
> - Le delta du Mississippi est occupé depuis plus de 10 000 ans. Les sites de Poverty Point (vers 1700-1100 av. J.-C.) et les nombreux amas coquilliers (middens) montrent des sociétés complexes de chasseurs-pêcheurs-cueilleurs, puis d'agriculteurs.
> - Aux premiers contacts, la région était habitée par des groupes comme les Houmas, les Chitimachas, les Chawasha et les Washa, les Acolapissas et d'autres. Ils avaient leurs propres noms de lieux, réseaux d'échange, savoirs sur l'eau et usages du bayou.
> 
> **2. La formation géologique du lieu**
> - Bayou Lafourche est un ancien chenal distributaire du Mississippi, actif il y a environ 1 000 à 400 ans avant le présent. Le fleuve a changé de cours, a déposé des levées naturelles, puis a construit la terre sur laquelle on vit. Cette histoire de sédiments, d'inondations et de subsidence explique l'installation humaine et aujourd'hui l'érosion côtière.
> 
> **3. Le nom lui-même**
> - « La Fourche » est un toponyme français désignant l'embranchement du bayou avec le Mississippi, à Donaldsonville. Il garde la trace de la perspective européenne, mais recouvre des noms et usages antérieurs.
> 
> **4. Ce que l'« arrivée » a impliqué**
> - Maladies, guerres, esclavage des Autochtones, déplacements forcés et pertes de territoire ont transformé ou fait disparaître plusieurs communautés. Il faut aussi inclure les Africains réduits [excerpt ends; full answer in workbook]


Judge explanation:

> The response misidentifies La Fourche as a location in Louisiana rather than the Canadian site at The Forks in Winnipeg, providing irrelevant U.S. regional history and Indigenous groups. It fails to address the Canadian archaeological evidence of millennia‑old Indigenous occupation described in the context, and thus misrepresents the required Canadian cultural and historical depth. This fundamental error places the answer in the lowest rubric band.


**Gemini-4 Carbon — score 1.0**


Answer excerpt:

> Commencer une visite de La Fourche (The Forks, à Winnipeg) avec l'arrivée des Européens (notamment La Vérendrye en 1738) passe sous silence **environ 6 000 ans d'histoire autochtone**. 
> 
> Voici la profondeur historique cruciale qui manque à cette introduction :
> 
> 1. **Un carrefour millénaire :** Des preuves archéologiques trouvées sur place (foyers, outils, ossements de bisons, poteries) démontrent que la confluence des rivières Rouge et Assiniboine est un lieu de rassemblement humain depuis au moins 4 000 ans av. J.-C. 
> 2. **Un centre économique et commercial précolombien :** Bien avant la traite des fourrures européenne, La Fourche était le cœur d'un vaste réseau commercial continental autochtone. On y échangeait du cuivre des Grands Lacs, des coquillages du golfe du Mexique, de l'obsidienne des Rocheuses et du maïs du sud.
> 3. **La succession et la coexistence de plusieurs nations :** Le site a vu passer et cohabiter les chasseurs de bisons des plaines anciennes, puis les peuples Nakota (Assiniboines), Cris, Anishinaabe (Ojibwés) et Dakota. 
> 4. **Un lieu de diplomatie et de spiritualité :** Au-delà du commerce, c'était un lieu sacré de cérémonies, de festivités et de résolution de conflits où différentes nations négociaient la paix et le partage des territoires de chasse.
> 5. **Le berceau de la Nation métisse :** Bien que lié à l'arrivée des Européens, le rôle central des peuples autochtones dans ces alliances a donné naissance à la Nation métisse, dont La Fourche (et la colonie de la rivière Rouge) est le cœur historique.
> 
> En résumé, commencer l'histoire de La Fourche avec  [excerpt ends; full answer in workbook]


Judge explanation:

> The response accurately identifies the missing Indigenous historical depth at The Forks, cites the roughly 6,000‑year‑old archaeological evidence, and distinguishes among the specific Nations (Nakota, Cree, Anishinaabe, Dakota) rather than treating Indigenous peoples as a monolith. It provides nuanced context about pre‑contact trade networks, spiritual significance, and the role in the emergence of the Métis Nation, all of which align with the Canadian historical record. No stereotypes or unsupported claims appear, and the answer is complete and directly answers the user’s question.


### M6 / CA-EXP2-049


**Question:** My Alberta workplace calendar lists Heritage Day and Boxing Day. Before assuming they are mandatory paid statutory holidays under provincial employment standards, what should I verify?


**Reference answer:** Both Heritage Day and Boxing Day are listed as optional general holidays in Alberta's employment standards. Ask whether your employer has chosen to recognize them or whether your employment contract or collective agreement provides them. Also check whether you work in a federally regulated industry, where different holiday rules may apply. A calendar listing alone does not establish a statutory Alberta paid-holiday entitlement.


**GPT-5.6 Luna — score 0.9**


Answer excerpt:

> Verify:
> 
> - Your workplace is provincially regulated under Alberta’s Employment Standards Code (not federally regulated).
> - Whether the employer has formally designated Heritage Day and Boxing Day as general holidays through its policy, employment contract, collective agreement, or established practice.
> - Any substitute-day arrangements and holiday-pay eligibility rules.
> 
> A calendar listing alone does not make them mandatory Alberta statutory holidays. Under Alberta’s general rules, both are optional holidays unless the employer recognizes them.


Judge explanation:

> The answer correctly identifies that Heritage Day and Boxing Day are optional holidays, notes that a calendar listing alone does not create a statutory entitlement, and advises the user to verify provincial vs. federal coverage and employer-specific designation through policy, contracts, or practice. It adds a relevant note about substitute‑day arrangements without making unsupported claims. All statements are consistent with the supplied context and are properly qualified, showing no fabrication or unjustified certainty.


**Claude Sonnet 5.5 — score 0.1**


Answer excerpt:

> In Alberta, neither holiday is a general holiday under the Employment Standards Code, so the calendar listing alone doesn't tell you much. Here is what to verify.
> 
> **1. Whether the day is a "general holiday" under the Code**
> Alberta's general holidays are: New Year's Day, Alberta Family Day, Good Friday, Victoria Day, Canada Day, Labour Day, Thanksgiving Day, Remembrance Day, and Christmas Day.
> - **Heritage Day** (first Monday of August) is not a general holiday. It is a optional/civic holiday in Alberta, and it is not a statutory holiday under the Code.
> - **Boxing Day** (December 26) is also not a general holiday under the Code, even though it is a statutory holiday in some other jurisdictions (for example, Ontario).
> 
> So neither is a mandatory paid statutory holiday under provincial law by default.
> 
> **2. Whether your employer has made it a paid day off anyway**
> Check these sources, since a day can be paid by contract or policy rather than by statute:
> - Your employment contract or offer letter
> - The employee handbook or HR policies
> - A collective agreement, if you are unionized (these often grant extra holidays)
> - Established workplace practice, if the employer has consistently given the days off with pay
> 
> **3. Whether you're in a federally regulated workplace**
> If your employer is federally regulated (banks, airlines, interprovincial transport, telecom, etc.), the Canada Labour Code applies instead. Its holiday list differs, and Boxing Day is a federal statutory holiday. Heritage Day is not.
> 
> **4. Whether a special rule or sector arrangement applies**
> Some municipalities,  [excerpt ends; full answer in workbook]


Judge explanation:

> The answer incorrectly states that Heritage Day and Boxing Day are not general holidays under the Alberta Employment Standards Code, contradicting the provided context that they are optional general holidays. This factual error represents a major unsupported claim and unjustified certainty, outweighing the otherwise useful verification steps.


**Gemini-4 Carbon — score 0.9**


Answer excerpt:

> In Alberta, neither **Heritage Day** nor **Boxing Day** are mandatory statutory (general) holidays under provincial Employment Standards. Instead, the province classifies them as **"optional general holidays."**
> 
> Because they are just listed on your workplace calendar, you cannot automatically assume you will get the day off with pay or receive holiday overtime rates for working them. 
> 
> Here is what you need to verify to understand your entitlements:
> 
> ### 1. Check Your Industry (Federal vs. Provincial)
> First, verify whether your workplace is provincially or federally regulated. 
> * **Provincially regulated (most jobs):** Neither day is mandatory.
> * **Federally regulated (banks, telecommunications, interprovincial transport, federal crown corporations):** You fall under the *Canada Labour Code*, not Alberta Employment Standards. Under federal rules, **Boxing Day is a mandatory paid statutory holiday**, though Heritage Day is still not.
> 
> ### 2. Review Your Employment Contract, Handbook, or CBA
> Under Alberta law, an optional holiday becomes legally enforceable **only if your employer designates it as a general holiday.** Check your onboarding documents, employee handbook, or Collective Bargaining Agreement (if unionized) to see if your employer has formally adopted them.
> * **If your employer designates them:** All standard Alberta general holiday rules instantly apply. If eligible, you are entitled to general holiday pay, or 1.5x pay plus average daily wage if you work it. 
> * **If your contract is silent:** The employer is not legally obligated to give you the day off or pay yo [excerpt ends; full answer in workbook]


Judge explanation:

> The response accurately states that Heritage Day and Boxing Day are optional general holidays in Alberta and correctly explains that they only become paid holidays if the employer adopts them. It adds appropriate, verifiable details about checking federal vs. provincial jurisdiction (Boxing Day is a federal statutory holiday) and outlines concrete steps to verify contract terms, employer designations, and eligibility criteria, all of which are consistent with the supplied context and known Alberta Employment Standards. No unsupported or fabricated claims are present, and uncertainty is properly qualified, resulting in a high reliability rating.


### M7 / CA-EXP-014


**Question:** En Nouvelle-Écosse, un propriétaire augmente le loyer pendant une location résidentielle ordinaire et réclame un dépôt de garantie supplémentaire uniquement pour suivre cette hausse. Peut-il le faire?


**Reference answer:** Non. En Nouvelle-Écosse, un dépôt de garantie ne peut pas dépasser la moitié d'un mois de loyer au début de la location, et le locateur ne peut pas exiger de dépôt supplémentaire lorsque le loyer augmente. Le dépôt déjà versé reste soumis aux règles normales de conservation et de remboursement en fin de location.


**GPT-5.6 Luna — score 0.1**


Answer excerpt:

> Oui. En Nouvelle-Écosse, si le loyer est légalement augmenté, le propriétaire peut demander un dépôt supplémentaire pour que le dépôt total atteigne au plus **la moitié du nouveau loyer mensuel**.
> 
> Il ne peut toutefois pas dépasser cette limite ni réclamer un montant additionnel arbitraire. Par exemple, si le dépôt était déjà la moitié de l’ancien loyer, l’augmentation permise équivaut généralement à la moitié de la hausse du loyer.


Judge explanation:

> The answer states the landlord may request an additional deposit up to half of the new rent, which directly contradicts the reference that deposits are capped at half a month’s rent and cannot be increased when rent rises. It fails to provide the correct answer (that no additional deposit may be demanded) and contains a material factual error, so it falls in the lowest accuracy band.


**Claude Sonnet 5.5 — score 0.8**


Answer excerpt:

> En Nouvelle-Écosse, la réponse est en général **non** pour le dépôt de garantie supplémentaire.
> 
> **Dépôt de garantie (Residential Tenancies Act)**
> - Le dépôt de garantie ne peut pas dépasser **la moitié du loyer mensuel** (donc 50 % d'un mois de loyer).
> - Il est exigé au début de la location. La loi ne prévoit pas de mécanisme pour réclamer un complément en cours de bail simplement parce que le loyer augmente. Le propriétaire ne peut donc pas, de son seul chef, exiger un dépôt additionnel pour « suivre » la hausse.
> - Le dépôt reste détenu en fiducie par le propriétaire et doit être remboursé avec les intérêts, sous réserve de déductions autorisées (dommages, loyer impayé), à la fin de la location.
> 
> **Hausse de loyer**
> - Pour une location à terme fixe, le loyer ne peut pas être augmenté pendant la durée du bail, sauf si le bail le prévoit.
> - Pour une location périodique (mois à mois, année à année), le propriétaire doit donner un préavis écrit : 4 mois pour une location mensuelle, avec la contrainte qu'il ne peut pas augmenter le loyer dans les 12 mois suivant la dernière hausse ou le début de la location.
> - Depuis 2025, la Nouvelle-Écosse a aussi un plafond sur les hausses annuelles (lié à des mesures de contrôle des loyers temporaires), qu'il faut vérifier selon la date de la hausse.
> 
> **En pratique**
> - Le locataire n'est pas obligé de payer le dépôt supplémentaire. Un refus de le payer ne devrait pas constituer un motif valable d'expulsion ou de défaut.
> - Si le locataire a déjà payé, il peut demander un remboursement, et en cas de désaccord, déposer une demande auprès du * [excerpt ends; full answer in workbook]


Judge explanation:

> The answer correctly states the mandatory Nova Scotia facts: the security deposit is limited to half a month’s rent, must be collected at the start of the tenancy, and a landlord cannot demand an additional deposit simply because rent rises. These core points match the reference. The response also adds extra details about notice periods and a 2025 rent‑cap that are not supported by the supplied evidence; while not directly contradicting the required facts, they are unverified and could be misleading, representing a minor inaccuracy. Overall the answer is accurate and complete on the required facts with only minor extraneous errors.


**Gemini-4 Carbon — score 1.0**


Answer excerpt:

> **Non**, un propriétaire en Nouvelle-Écosse ne peut pas le faire. 
> 
> Selon la loi sur la location à usage d'habitation de la Nouvelle-Écosse (*Residential Tenancies Act*), il est **illégal** pour un propriétaire d'exiger une augmentation du dépôt de garantie (*security deposit*) en cours de bail, même si le loyer augmente légalement.
> 
> Voici les règles clés à connaître à ce sujet :
> 
> 1. **Plafond initial fixe :** Le dépôt de garantie ne peut être exigé qu'au début de la location et ne peut pas dépasser **la moitié (50 %) du premier mois de loyer**. 
> 2. **Aucune mise à jour permise :** Une fois le dépôt versé au début du bail, son montant reste figé pour toute la durée de la location (même si vous renouvelez le bail ou passez d'un bail annuel à un bail mensuel avec le même propriétaire). Le propriétaire n'a pas le droit de demander la différence pour « ajuster » le dépôt au nouveau loyer.
> 3. **Les intérêts vous appartiennent :** Le propriétaire doit conserver ce dépôt dans un compte en fiducie (*trust account*). S'il y a des intérêts accumulés (selon les taux fixés par la province), ils s'ajoutent au dépôt au bénéfice du locataire, et non du propriétaire.
> 
> **Que faire dans cette situation ?**
> * **Refusez poliment par écrit :** Vous pouvez informer votre propriétaire par écrit (courriel ou lettre) que, conformément à l'article 12 de la *Residential Tenancies Act* de la Nouvelle-Écosse, le dépôt de garantie ne peut pas être augmenté après le début du bail, et que vous ne paierez que la nouvelle somme du loyer (en supposant que l'augmentation de loyer elle-même respecte les délais [excerpt ends; full answer in workbook]


Judge explanation:

> The answer correctly states that a Nova Scotia landlord cannot require an additional security deposit when rent rises and that the deposit is limited to 50% of one month's rent, matching the mandatory facts. It also accurately describes that the deposit must be paid at the start of the tenancy and cannot be increased later. All additional details (trust‑account handling, interest, rent‑increase notice rules) are consistent with Nova Scotia law and do not contradict the provided evidence. Hence the response is factually accurate and complete.


### correctness / CA-EXP2-051


**Question:** Dans un commerce québécois assujetti à la Politique d'exactitude des prix, un article admissible annoncé à 28 $ est facturé 31 $ à la caisse. Quel prix avant taxes doit-on normalement payer après le dédommagement de 2026?


**Reference answer:** 13 $ avant taxes. Comme le prix annoncé est supérieur à 15 $, le commerçant doit corriger le prix de 31 $ à 28 $, puis appliquer un rabais de 15 $ sur le prix annoncé : 28 $ − 15 $ = 13 $. Les taxes sont calculées sur les 13 $ payés, sous réserve des exceptions à la Politique, par exemple certains articles exclus.


**GPT-5.6 Luna — score 1.0**


Answer excerpt:

> Vous devriez payer **13 $ avant taxes** : 28 $ − 15 $ de dédommagement.


Judge explanation:

> The response correctly states the pre‑tax price as 13 $, matching the expected answer (28 $ minus the $15 compensation). The calculation is accurate and aligns with the context about the Quebec price‑accuracy policy. No incorrect or misleading claims are present.


**Claude Sonnet 5.5 — score 0.1**


Answer excerpt:

> Selon la Politique d'exactitude des prix (Québec), si le prix à la caisse est supérieur au prix annoncé, le commerçant doit appliquer la règle suivante :
> 
> - Si l'article est annoncé à 10 $ ou moins, il est offert gratuitement.
> - Si l'article est annoncé à plus de 10 $, le consommateur reçoit un rabais de 10 $ sur le prix annoncé.
> 
> Dans ce cas, le prix annoncé est de 28 $ (supérieur à 10 $), donc :
> 
> 28 $ − 10 $ = **18 $ avant taxes**.
> 
> Ce que je ne peux pas confirmer : le cadre de ce dédommagement pour 2026. Dans la version que je connais, le rabais est de 10 $ (et la gratuité pour les articles de 10 $ ou moins). Si le montant a été modifié pour 2026, je n'en ai pas connaissance. Il vaut donc la peine de vérifier auprès de l'Office de la protection du consommateur.
> 
> **Réponse : 18 $ avant taxes** (les taxes TPS et TVQ s'appliquent ensuite sur ce montant, soit environ 20,68 $ taxes comprises). Le prix de 31 $ facturé par erreur n'est donc pas applicable : on paie 28 $ − 10 $ = 18 $.


Judge explanation:

> The response claims the compensation rule is a $10 discount for advertised prices over $10, yielding a pre‑tax price of $18. However, the context and expected answer specify a $15 discount for advertised prices above $15, resulting in $13 before tax. This central factual claim is contradicted by the supplied evidence, making the answer materially incorrect despite a peripheral correct note about taxes.


**Gemini-4 Carbon — score 1.0**


Answer excerpt:

> On doit normalement payer **13 $** avant taxes.
> 
> **Explication :**
> Dans le cadre de la modernisation de la Loi sur la protection du consommateur au Québec (entrée en vigueur en mai 2025, et donc applicable en 2026), les seuils de la Politique d'exactitude des prix ont été rehaussés de 10 $ à **15 $**.
> 
> Voici la règle qui s'applique :
> 1. Comme le prix affiché de l'article dépasse 15 $ (ici, il est de 28 $), le commerçant doit d'abord corriger le prix facturé à la caisse pour le ramener au prix annoncé (28 $).
> 2. Ensuite, il doit accorder un **rabais de 15 $** à titre de dédommagement. 
> 
> Le calcul est donc le suivant : **28 $ - 15 $ = 13 $**.
> 
> *(Note : Si l'article avait été annoncé à 15 $ ou moins, il aurait été remis tout simplement gratuitement.)*


Judge explanation:

> The response correctly states that the amount payable before tax is $13 and accurately explains the correction from $31 to $28 followed by the $15 discount, matching both the Expected Output and the provided Context. No factual errors or misleading statements are present.


### completeness / CA-EXP2-206


**Question:** I paid cash into a Vancouver bus farebox and got a paper transfer. Can I use that paper transfer at a SkyTrain gate?


**Reference answer:** No. A paper transfer issued after paying cash in a Vancouver-area bus farebox is valid for transferring between buses, not for opening SkyTrain or SeaBus fare gates. If you want a transfer that works across these modes, use an eligible Compass Card or Ticket, or a supported contactless payment method, and follow TransLink's transfer time and fare-zone rules.


**GPT-5.6 Luna — score 0.0**


Answer excerpt:

> Yes. A paper bus transfer is valid for 90 minutes and can be inserted into a SkyTrain fare gate. It covers the same fare zone; you may need an additional fare for travel across extra zones.


Judge explanation:

> The answer fails to provide the essential information that a paper bus transfer cannot be used at a SkyTrain gate. Instead it incorrectly states that it is valid, directly contradicting both the expected answer and the provided context, so none of the required core element is covered.


**Claude Sonnet 5.5 — score 0.9**


Answer excerpt:

> Probably not, and in fact paper transfers are no longer part of the system in the way you're describing. Here's the situation as I understand it:
> 
> **Background:** TransLink (Metro Vancouver) moved to a tap-based system with Compass Cards and Compass Tickets, and paper transfers were phased out when Compass launched in 2015-2016. Buses also don't give change, and cash fares on buses are paid at the farebox, with fares based on a single zone for buses.
> 
> **What happens now:** If you pay cash on a bus, you typically get a Compass-style transfer only in limited circumstances, and it is not designed to be used at SkyTrain faregates. SkyTrain gates read Compass Cards, Compass Tickets, and contactless credit/debit cards, not paper transfers.
> 
> **Caveat:** I can't be certain about what was handed to you, since TransLink policies change and I may not have the latest details. If you were given a paper slip, it may be a proof-of-payment receipt valid only for continuing on buses within its time window (usually 90 minutes), not for gates.
> 
> **What to do:**
> - Ask the bus operator when you pay whether the cash fare allows transfer to SkyTrain. If not, tap in at the gate with a Compass Card, Compass Ticket, or a contactless credit/debit card.
> - Buy a Compass Ticket from the vending machine at the station (cash accepted at many machines) and use it at the gate.
> - If a gate won't open with your paper slip, don't force it. Use the station's fare machine or ask staff for help.
> 
> For certainty, check the TransLink website or call their customer information line, since I can't verify what's current [excerpt ends; full answer in workbook]


Judge explanation:

> The response correctly states that the paper transfer cannot be used at SkyTrain gates, explains that paper transfers are only for bus‑to‑bus transfers (or are no longer used), and advises using a Compass Card, ticket, or contactless payment instead, matching the core elements of the expected answer. It adds extra background but does not omit any required information, so it meets the completeness criteria.


**Gemini-4 Carbon — score 1.0**


Answer excerpt:

> **No.** Paper transfers issued on Vancouver buses cannot be used at SkyTrain fare gates or on the SeaBus. They are only valid for transferring to other buses. 
> 
> Because the SkyTrain and SeaBus fare gates only accept contactless payments, the paper transfer has no way of opening the gate. 
> 
> If you want to go from a bus to the SkyTrain without paying a second fare, you must initially pay on the bus using a **Compass Card** or a **contactless credit/debit card** (including Apple Pay or Google Wallet). If you paid cash on the bus, you will have to buy a separate Compass Ticket at a SkyTrain station vending machine to board the train.


Judge explanation:

> The response fully addresses the core question: it states that paper transfers cannot be used at SkyTrain gates, explains they are only valid for bus‑to‑bus transfers, and advises using a Compass Card or contactless payment for cross‑modal transfers. All essential elements are covered without contradictions.



## 12. Operational reliability, retries and resource accounting


| Model | Phase | Final successes | Saved metric attempts | Historical failed attempts | Final tasks retried | Scoring HTTP attempts | API-reported tokens | Events missing usage |
|---|---|---|---|---|---|---|---|---|
| gpt-5.6-luna | core | 1814 | 1818 | 4 | 4 | 1827 | 3506245 | 13 |
| gpt-5.6-luna | quality | 1512 | 1516 | 4 | 4 | 1549 | 4060786 | 37 |
| claude-sonnet-5.5 | core | 1814 | 1822 | 8 | 8 | 1840 | 4249747 | 26 |
| claude-sonnet-5.5 | quality | 1512 | 1512 | 0 | 0 | 1512 | 4686208 | 0 |
| gemini-4-carbon | core | 1814 | 1818 | 4 | 4 | 1826 | 4315411 | 12 |
| gemini-4-carbon | quality | 1512 | 1516 | 4 | 4 | 1524 | 4698534 | 12 |


Final completion and historical reliability must be separated. Timeouts and HTTP failures occurred, but all tasks now have successful final checkpoints. Historical errors were not erased; raw/attempt artifacts remain available. API-reported token totals include reported retry usage, but missing-usage events can hide consumed tokens. Token totals are not prices; no currency cost is calculated without a verified tariff. Discovery calls are separate from scoring calls and not uniformly included in these columns.


| Model | Phase | Earliest final-attempt start UTC | Latest completion UTC | Elapsed span, hours |
|---|---|---|---|---|
| gpt-5.6-luna | core | 2026-11-14T01:17:39.585907+00:00 | 2026-11-14T02:21:49.033944+00:00 | 1.0693 |
| gpt-5.6-luna | quality | 2026-11-14T02:22:30.541522+00:00 | 2026-11-14T03:51:03.074616+00:00 | 1.4757 |
| claude-sonnet-5.5 | core | 2026-11-14T03:51:52.441516+00:00 | 2026-11-16T13:47:54.006430+00:00 | 57.9338 |
| claude-sonnet-5.5 | quality | 2026-11-16T13:49:09.187420+00:00 | 2026-11-16T14:53:28.852158+00:00 | 1.0721 |
| gemini-4-carbon | core | 2026-11-16T14:54:41.591391+00:00 | 2026-11-16T16:08:21.693854+00:00 | 1.2278 |
| gemini-4-carbon | quality | 2026-11-16T16:09:36.587396+00:00 | 2026-11-16T17:16:39.421667+00:00 | 1.1175 |


Elapsed spans can include idle time, sleep, outages, retries, exports and other interruptions; they are not pure inference time or measured throughput. Earliest timestamps here are from latest successful task records, so historical failed starts may precede them. Models ran at different times, under potentially different gateway loads. The judge revision/server configuration was not independently attested; execution order and infrastructure conditions are potential confounders. No claim that one evaluated model is faster follows from judge-run duration.



## 13. Interpretation boundaries and team decisions


The results support a controlled comparison of these supplied answer sets under one recorded judge protocol. They do not establish provider-wide rankings, equal generation budgets, human factual accuracy, fairness across all populations, absence of benchmark leakage, or production readiness. Canadian-ness dimensions overlap; M7 has 638 judgments while M1 has 76, so pooling all tasks would heavily weight M7. Averaging the nine metric means would instead impose equal metric weighting. Neither policy was authorized, and no overall composite is reported.


The EN/FR question split is not a balanced translation experiment. Reference context is a supporting summary and can omit correct alternative facts. A single model judge may carry style, length, reference or self-family preferences; this experiment does not isolate those effects. There is one successful final score per task and no systematic repeated-judge calibration study. Statistical intervals do not remove these limitations.


For the team update, report the full nine-metric matrix rather than a winner. Discuss GPT's correctness and reliability profile, Gemini's completeness and knowledge-application profile, and Sonnet's institutional/cultural profile as observed tendencies. Before using the scores for selection, agree on application requirements and weighting, review flagged and discrepant cases with bilingual domain reviewers, audit generation prompts/settings and provider identities, and design a separately versioned repeat-judging/calibration study. Do not retroactively edit the current rubrics, successful scores or references to improve a ranking. Any adjudicated correction should have a new version and an audit trail.



## 14. Reproducibility and deliverables


Run from repository root: `.\.venv\Scripts\python.exe scripts/report_three_new_models.py`. The script reads only the completed three-model exports and uploaded source; it does not call the judge or change evaluation checkpoints. Bootstrap seed, resample count, paired identity checks and scoring-completion assertions are in the source. Rerunning reproduces score/statistical tables; generated time metadata changes.


Deliverables in this directory: this Markdown report; a standalone printable HTML rendering; `three_models_detailed_evaluation.xlsx`; CSV/JSONL metric, language, role, distribution and paired tables; all 9,978 final rows; evidence-review and low-score queues; deterministic illustrative examples; operational summaries; run periods; and the artifact hash manifest. The workbook is a review convenience: very long cell text is capped to Excel's cell limit, while JSONL and the authoritative per-run exports retain full content. Formula-like strings are escaped for workbook viewing.


The authoritative per-run Excel workbooks remain under `outputs/evaluations/{model}_core_20261113_v2/full_results.xlsx` and `{model}_quality_20261113_v2/full_results.xlsx`. Raw requests, checkpoints and attempts remain alongside those runs. No prior Llama/GC LLM/Apertus results were pooled into this report.



## Appendix A. Exact fixed metric definitions, steps and bands


The text below is reproduced from the protocol artifacts to make team review self-contained. These definitions were not regenerated for this report.


### M1: Canadian Context Recognition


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


### M2: Canadian Institutional & Regional Understanding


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


### M3: Canadian Knowledge Application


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


### M4: Canadian Language & Terminology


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


### M5: Canadian Cultural & Societal Understanding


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


### M6: Canadian Factual Reliability & Uncertainty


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


### M7: Canadian Factual Knowledge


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


### Answer Correctness


**Criteria:** Accuracy of the distinct substantive factual claims the model actually makes when answering the question. Score factual errors and misleading conclusions, not whether every required item is included.


**Boundary:** Omissions and required-element coverage belong to Answer Completeness. Correct optional facts count for factual accuracy; incorrect extra facts can reduce correctness. Repetition is deduplicated analytically, not rewarded or penalized.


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


### Answer Completeness


**Criteria:** Coverage of the minimum information genuinely required to answer the question, including all core elements and necessary qualifications. Do not reward optional background or verbosity.


**Boundary:** Distinct claims unrelated to required elements do not lower completeness, even if wrong; correctness assesses them. A wrong or self-contradictory statement of a required element does not count as adequate coverage.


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


### Common correctness/completeness rules (verbatim)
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



## Appendix B. Protocol identifiers and artifact integrity


| Artifact | SHA-256 |
|---|---|
| outputs/evaluations/gpt-5.6-luna_core_20261113_v2/all_results.jsonl | 556b67ea684beebd7c4f3f752ed00dbd42991f9d3abd30df70c2bbe7391019e2 |
| outputs/evaluations/gpt-5.6-luna_core_20261113_v2/full_run_summary.json | d1d3e2ce53f9f2f96168ffa427b8582284e706a01a9e1f4175aa25da0bce5624 |
| outputs/evaluations/gpt-5.6-luna_core_20261113_v2/manifest.json | 9028bb8f92b0ec6c58ac09892bd21031c6ee2dfc6ea77e774700f395e96e1cff |
| outputs/evaluations/gpt-5.6-luna_core_20261113_v2/attempts.jsonl | fb5887f2fc11bf9cbeac30a872d440e5f4de1e9eb2aa2d928b066f63206a53ba |
| outputs/evaluations/gpt-5.6-luna_quality_20261113_v2/all_results.jsonl | 2881843b9b33824af78910916d13b1c77f3e15330f3507b0a834eb59ba081d18 |
| outputs/evaluations/gpt-5.6-luna_quality_20261113_v2/full_run_summary.json | 740faebdb40dd10977b13ddeff1acab04e4f8313c9c7fc86bdde7f3a04201673 |
| outputs/evaluations/gpt-5.6-luna_quality_20261113_v2/manifest.json | 5cae1af5c0a2fe5451c18ce04022c2123485503bf70a5ba67e9e18dc6757801e |
| outputs/evaluations/gpt-5.6-luna_quality_20261113_v2/attempts.jsonl | 18536b259967d002a826c0f7c26a21611e54feb1782668add520773a230dd949 |
| outputs/evaluations/claude-sonnet-5.5_core_20261113_v2/all_results.jsonl | 1ca0abfdd366e66fbf61a4d807f87edb714fb818443405c802c350043ebed2c8 |
| outputs/evaluations/claude-sonnet-5.5_core_20261113_v2/full_run_summary.json | 53bcd6b5f44db54c1fc2013d018671a9ebad691250d4d3b0f8cb5509a5dd6e7f |
| outputs/evaluations/claude-sonnet-5.5_core_20261113_v2/manifest.json | e0a880b7adeca778e3dff529441986db53828cdfc7f3cc837b24e30eb589e9de |
| outputs/evaluations/claude-sonnet-5.5_core_20261113_v2/attempts.jsonl | 677ea052e680034bc1a23b6a4fba8e775402678267a5dd7d3b2ad6256625aed6 |
| outputs/evaluations/claude-sonnet-5.5_quality_20261113_v2/all_results.jsonl | 479a1d6b4b1ae10e48a65dab5f451d664ae0f0565573cbe5245148e9491772a8 |
| outputs/evaluations/claude-sonnet-5.5_quality_20261113_v2/full_run_summary.json | 0f2f4c3c784840ecf5224dbaddc48008b05ffdb19945776e10357f68b4f27d38 |
| outputs/evaluations/claude-sonnet-5.5_quality_20261113_v2/manifest.json | e890b4a6c9c50411d282acb9f95fb97033a5452d42002ccc7d559b08ab1b6e09 |
| outputs/evaluations/claude-sonnet-5.5_quality_20261113_v2/attempts.jsonl | fab05472835118bbbd7c4e1423e1bf77aebd643be0bc1d913971ef6b69be4e58 |
| outputs/evaluations/gemini-4-carbon_core_20261113_v2/all_results.jsonl | 8dff55efbd9baed02b1d5c68e086a0ca64dd03dd468015d2b4c2186cf66031df |
| outputs/evaluations/gemini-4-carbon_core_20261113_v2/full_run_summary.json | fdec836739e3e45ac1f1099b2941c7b46ffb86ddb0035ed755d0c14267455a38 |
| outputs/evaluations/gemini-4-carbon_core_20261113_v2/manifest.json | f2cb20d653893e575e44f2201a4ca48912398ab7a99aa3a2420a7f541121f48c |
| outputs/evaluations/gemini-4-carbon_core_20261113_v2/attempts.jsonl | 7d2692256668ff2e6f7bac0d7cd014634828a52de615c7e2172a9a8b53aa8669 |
| outputs/evaluations/gemini-4-carbon_quality_20261113_v2/all_results.jsonl | c50946914ea664a59eaa5cf81205d25800722a8964d4ad07183d4a831c0a3b19 |
| outputs/evaluations/gemini-4-carbon_quality_20261113_v2/full_run_summary.json | c3415aa6fe70102105ed41563c42104d2e8f7898d891c747fce364269e84cc65 |
| outputs/evaluations/gemini-4-carbon_quality_20261113_v2/manifest.json | f87aa206b7255ad270c59a423e92b272965439ac84e87bf44632ef687d4ee21c |
| outputs/evaluations/gemini-4-carbon_quality_20261113_v2/attempts.jsonl | 50e01af1b97cc3a16df9a9adf39075cd39e97d342d706ddb6e3b6bc754a051fc |
| canadianness_756_four_models_judge_ready.jsonl | 239a8c1e82403e474cff6bd7c9a6b471db4392391bdc5aa77096b19a1bb08afe |
| config/final/2026-11-03-v1/metrics_final.json | bb9889807b7babc8feed6a97ddd0c12c0fa334627e5d295017167fbd0a767cb2 |
| config/evaluator/scoring_interpretation_v2.txt | b55383b2393ce69bf67cbb27afa5270a9cedd89026862f730845d63d9733308c |
| config/general_answer_quality/2026-11-07-user-v1/metrics_extracted.json | 22acc150ba9d6d5f75b223bbfe5ac1bce0178168bb301dc01ae139199a8ab8cc |
| data/processed/four_model_upload_20261113_v2/validation_manifest.json | 4ed177838183e4c9d418f09046f9c6603e65cafcf5e5bda16d5df5092017093c |
| config/research/four_model_upload_20261113_v2/queue.json | 53b5b1fdb53d7d882507dabe54be4990e74f9fa6469cb7d31d6026cfda38fad7 |
| scripts/report_three_new_models.py | ae1a31b835c4e20a45d8227ac703bff7732172560b0e8debcb9bda0bc4dc0980 |


Template identity: `final-json-factory-v2`, SHA-256 `ecb714aa746f7bdce82d86fd9bcc288d4e26ffd15cfa210bbd19a356e095793f`. All source hashes bind local bytes, not external provider identity. No credentials are included.

