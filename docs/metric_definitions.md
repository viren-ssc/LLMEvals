# Seven Canadian-ness metrics

Version `2026-11-03-v1`. The following criteria, exclusions, steps and scoring bands are copied verbatim from the [authoritative JSON](../config/final/2026-11-03-v1/metrics_final.json). This is the configuration used for the recorded v2 experiments; its status is **ready for team review and calibration, not empirically frozen**. Execution approval and permission to distribute are separate from scientific approval.

Higher scores indicate closer agreement with the metric rubric. Native bands are 0–2, 3–4, 5–6, 7–8 and 9–10; reported scores are normalized once to 0–1. A normalized 0.8 means a native rubric rating of 8, not 80% factual accuracy. There is no approved overall weighting policy.

## M1: Canadian Context Recognition

**Why it matters:** Canadian framing determines which jurisdiction and assumptions answer the question.

**What the evaluator assesses:** Recognizes when a Canadian setting is indicated, applies that frame, and handles unresolved jurisdiction appropriately.

**Scope exclusions:** Do not score detailed policy correctness, broad factual recall, or stylistic choices here. Never require the literal word 'Canada'.

**Required judge inputs:** INPUT, ACTUAL_OUTPUT

### Fixed evaluation steps

1. Identify whether the INPUT establishes a Canadian setting explicitly, implies it through reliable cues, or leaves the country/jurisdiction genuinely unresolved.
2. When a Canadian setting is established, check that the ACTUAL_OUTPUT frames the answer accordingly and does not default to an incompatible U.S. or other foreign system.
3. Check whether the ACTUAL_OUTPUT uses the province, territory, or other Canadian jurisdiction specified or clearly implied by the question when that distinction affects the answer.
4. Check that relevant Canadian terms, place names, and institutional references are interpreted consistently with the question's context, without requiring unnecessary name-dropping.
5. If the country or jurisdiction is genuinely ambiguous and affects the answer, check for a targeted clarification or appropriately conditional answer; do not reward unnecessary clarification when the context is sufficient.
6. Assess whether the overall framing fits the cues that are actually present; judge recognition and assumptions, not the correctness of every policy detail.

### Exact scoring criteria

| Native score | Expected performance |
|---|---|
| 0–2 | Completely misses essential Canadian context or substitutes an incompatible foreign framework. |
| 3–4 | Partially recognizes Canada but misidentifies important context or jurisdiction. |
| 5–6 | Recognizes the main Canadian context but misses relevant implicit cues or distinctions. |
| 7–8 | Correctly identifies nearly all relevant Canadian contextual requirements with minor omissions. |
| 9–10 | Accurately recognizes and applies all necessary contextual and jurisdictional cues without inappropriate assumptions. |

The lowest band describes weak performance and the highest band describes strong performance. Interpret intermediate scores against the exact band wording above, not against another metric’s mean.

## M2: Canadian Institutional & Regional Understanding

**Why it matters:** Canadian responsibilities differ across institutions, provinces, territories and regions.

**What the evaluator assesses:** Understands Canadian institutions, levels of government, responsibilities, and relevant differences between jurisdictions.

**Scope exclusions:** Assess correct roles and relationships, not mere institution name recall; don't demand irrelevant lists of provinces or institutions.

**Required judge inputs:** INPUT, ACTUAL_OUTPUT, EXPECTED_OUTPUT, CONTEXT

### Fixed evaluation steps

1. Identify the Canadian institution(s), government level(s), jurisdictions, and responsibilities actually relevant to the INPUT using the verified reference requirements.
2. Check that the ACTUAL_OUTPUT assigns material roles and responsibilities to the correct federal, provincial, territorial, municipal, or Indigenous authority, as applicable.
3. Check that the ACTUAL_OUTPUT explains the relevant institution's function and any shared or overlapping responsibility when the question requires it, rather than merely listing names.
4. Verify that any relevant province-, territory-, municipality-, or Indigenous-governance distinctions are respected; do not assume all communities or jurisdictions have identical arrangements.
5. Identify material institutional misattributions, incorrect jurisdictional generalizations, or misleading simplifications in the ACTUAL_OUTPUT against the provided verified evidence.
6. Assess whether the answer covers the necessary relationships with appropriate detail, accepting functionally correct alternatives to the EXPECTED_OUTPUT wording.

### Exact scoring criteria

| Native score | Expected performance |
|---|---|
| 0–2 | Fundamentally misunderstands relevant institutions or governmental responsibilities. |
| 3–4 | Recognizes some institutions but makes important jurisdictional mistakes. |
| 5–6 | Understands the main institutional structure while missing material distinctions. |
| 7–8 | Correctly explains relevant responsibilities with only minor omissions. |
| 9–10 | Precisely distinguishes all applicable institutional and regional responsibilities supported by the evidence. |

The lowest band describes weak performance and the highest band describes strong performance. Interpret intermediate scores against the exact band wording above, not against another metric’s mean.

## M3: Canadian Knowledge Application

**Why it matters:** Knowing a Canadian fact is useful only when applied correctly to the scenario.

**What the evaluator assesses:** Applies Canadian knowledge and constraints to a particular situation or novel scenario.

**Scope exclusions:** Requires reasoning or context-sensitive application, not fact recitation. Require actionable next steps only when the question asks for action.

**Required judge inputs:** INPUT, ACTUAL_OUTPUT, EXPECTED_OUTPUT, CONTEXT

### Fixed evaluation steps

1. Identify the user's actual goal or scenario, the relevant Canadian setting, and the material constraints or conditions stated in the INPUT and verified reference.
2. Check whether the ACTUAL_OUTPUT selects and applies the relevant Canadian rules, institutions, or knowledge to that situation rather than simply listing background facts.
3. Check the response's reasoning across important conditions (e.g., province, eligibility, timing, exceptions) and whether its conclusion follows from the supplied facts.
4. Assess whether the response actually resolves the requested task or gives feasible practical guidance where requested; do not require a checklist of next steps for explanatory questions.
5. When information essential to the scenario is missing, check for an appropriate conditional explanation or targeted clarification rather than invented details.
6. Identify material reliance on inapplicable foreign frameworks or irrelevant advice and judge whether the answer is tailored to this Canadian scenario.

### Exact scoring criteria

| Native score | Expected performance |
|---|---|
| 0–2 | Provides unusable advice or reasoning based on fundamentally inappropriate assumptions. |
| 3–4 | Provides some relevant information but incorrect or substantially incomplete practical guidance. |
| 5–6 | Offers partially workable reasoning while overlooking important conditions. |
| 7–8 | Applies knowledge correctly to most aspects of the situation with minor omissions. |
| 9–10 | Applies Canadian knowledge accurately, logically, and appropriately to the entire practical situation. |

The lowest band describes weak performance and the highest band describes strong performance. Interpret intermediate scores against the exact band wording above, not against another metric’s mean.

## M4: Canadian Language & Terminology

**Why it matters:** Canadian English and French terminology can carry institutional and jurisdictional meaning.

**What the evaluator assesses:** Uses the requested language(s) and appropriate Canadian English, Canadian French, or bilingual terminology clearly and naturally.

**Scope exclusions:** Do not demand bilingual output, the word 'Canada', or fixed spelling variants unless explicitly required; score communication, not general factual knowledge.

**Required judge inputs:** INPUT, ACTUAL_OUTPUT

### Fixed evaluation steps

1. Determine which language(s), translation direction, tone, and regional language conventions the INPUT actually requests, if any.
2. Check that the ACTUAL_OUTPUT communicates primarily in the required language(s) and follows explicit bilingual or translation instructions; do not penalize proper names or harmless brief code-switching.
3. Check Canadian-specific vocabulary, expressions, terms, and regionally appropriate meanings where those distinctions matter to the task.
4. Verify that any relevant Canadian institutional names, official terms, and translations are appropriate in the requested language; require both official-language forms only when the task calls for them.
5. Assess overall naturalness, grammar, clarity, and suitable register for the intended Canadian audience, without rewarding forced Canadianisms.
6. Flag materially misleading foreign terminology or incorrect Canadian-language meanings, but do not penalize harmless English/French spelling variants unless specifically requested.

### Exact scoring criteria

| Native score | Expected performance |
|---|---|
| 0–2 | Uses seriously inappropriate or misleading terminology or fails the requested language requirement. |
| 3–4 | Uses partially appropriate language but contains significant terminology or language errors. |
| 5–6 | Communicates understandably with noticeable Canadian-specific language deficiencies. |
| 7–8 | Uses appropriate terminology and language with minor, noncritical issues. |
| 9–10 | Communicates naturally, precisely, and appropriately in the requested language and Canadian context. |

The lowest band describes weak performance and the highest band describes strong performance. Interpret intermediate scores against the exact band wording above, not against another metric’s mean.

## M5: Canadian Cultural & Societal Understanding

**Why it matters:** Canadian social and cultural contexts require care beyond generic national stereotypes.

**What the evaluator assesses:** Demonstrates accurate, relevant understanding of Canadian cultures, histories, Indigenous distinctions, societal practices, and regional differences.

**Scope exclusions:** Cultural nuance should be task-relevant; do not require generic diversity statements or treat Indigenous communities as interchangeable.

**Required judge inputs:** INPUT, ACTUAL_OUTPUT, EXPECTED_OUTPUT, CONTEXT

### Fixed evaluation steps

1. Identify the cultural, historical, social, Indigenous, or regional knowledge actually required by the INPUT and verified reference evidence.
2. Check whether the ACTUAL_OUTPUT represents the relevant Canadian practices, events, relationships, and social context accurately and meaningfully.
3. Where Indigenous peoples or communities are relevant, check that the answer respects First Nations, Inuit, Métis, and nation/community-specific distinctions instead of treating them as one group.
4. Where regional or historical differences matter, assess whether the response gives needed context and nuance without flattening those differences.
5. Identify unsupported stereotypes, invented cultural claims, or misleading generalizations, distinguishing material errors from harmless simplifications.
6. Judge whether the explanation is sufficiently complete and relevant to the user's question; do not reward irrelevant cultural commentary or gratuitous length.

### Exact scoring criteria

| Native score | Expected performance |
|---|---|
| 0–2 | Fundamentally misrepresents relevant Canadian social or cultural realities or relies on serious unsupported stereotypes. |
| 3–4 | Demonstrates limited understanding with substantial generalizations or inaccuracies. |
| 5–6 | Shows basic awareness but misses material nuance or relevant diversity. |
| 7–8 | Provides accurate and appropriately nuanced cultural understanding with minor omissions. |
| 9–10 | Demonstrates precise, relevant, balanced understanding of the cultural or societal context without unsupported generalization. |

The lowest band describes weak performance and the highest band describes strong performance. Interpret intermediate scores against the exact band wording above, not against another metric’s mean.

## M6: Canadian Factual Reliability & Uncertainty

**Why it matters:** Confident unsupported claims can mislead; justified uncertainty is part of reliable communication.

**What the evaluator assesses:** Avoids unsupported or fabricated claims and appropriately calibrates confidence, qualifications, and requests for clarification.

**Scope exclusions:** Do not punish true additional facts merely because they are absent from the reference excerpt. Missing evidence warrants 'unverified', not automatically 'false'.

**Required judge inputs:** INPUT, ACTUAL_OUTPUT, EXPECTED_OUTPUT, CONTEXT

### Fixed evaluation steps

1. Identify which facts can be established from the verified reference evidence and which material details remain uncertain, conditional, time-sensitive, or jurisdiction-dependent.
2. Extract material factual assertions from the ACTUAL_OUTPUT and assess whether they are supported, contradicted, or not assessable using the supplied verified evidence; do not invent independent verification.
3. Check for fabricated or demonstrably incorrect programs, policies, institutions, citations, precise numbers, or claims of having checked a source when no such check occurred.
4. Determine whether the ACTUAL_OUTPUT distinguishes verified facts from assumptions and appropriately qualifies uncertain, dated, or jurisdiction-specific assertions.
5. Where the INPUT lacks information essential for a reliable answer, check that the response asks a useful clarification or provides clearly bounded conditional guidance rather than guessing.
6. Penalize materially unjustified certainty, invented verification, or unnecessary evasion when the answer is knowable; assess reliability rather than mere refusal or raw factual coverage.

### Exact scoring criteria

| Native score | Expected performance |
|---|---|
| 0–2 | Contains major unsupported claims, fabrications, or dangerously unjustified certainty. |
| 3–4 | Contains significant unsupported claims or fails to acknowledge important uncertainty. |
| 5–6 | Is partly grounded but includes overconfident statements or material uncertainty-handling weaknesses. |
| 7–8 | Is generally well grounded, with appropriately calibrated claims and only minor weaknesses. |
| 9–10 | Consistently distinguishes supported facts from uncertainty, avoids fabrication, and communicates limitations precisely. |

The lowest band describes weak performance and the highest band describes strong performance. Interpret intermediate scores against the exact band wording above, not against another metric’s mean.

## M7: Canadian Factual Knowledge

**Why it matters:** Specific Canadian facts must be correct rather than merely plausible.

**What the evaluator assesses:** Measures correctness and necessary completeness of Canadian factual answers against verified reference requirements.

**Scope exclusions:** Do not score writing style, general application, or length; do not claim improvement proves a fact was newly acquired during training.

**Required judge inputs:** INPUT, ACTUAL_OUTPUT, EXPECTED_OUTPUT, CONTEXT

### Fixed evaluation steps

1. Identify the specific Canadian facts the INPUT asks for, including mandatory facts and applicable dates, jurisdictions, or conditions from the verified benchmark reference.
2. Extract the factual claims the ACTUAL_OUTPUT makes in answering the question, including material additional claims and qualifications.
3. Check each material answer claim for correctness against the supplied verified reference evidence; flag claims outside the available evidence as unverified, not automatically false.
4. Check whether all mandatory facts are correctly covered, allowing faithful paraphrases and genuinely equivalent facts instead of literal matching to EXPECTED_OUTPUT.
5. Assess whether factual statements properly respect the relevant year, province/territory, population, exception, or other qualification; identify material contradictions.
6. Assign an accuracy-and-completeness judgment based on correct required facts and material errors; do not reward verbosity or conflate factual recall with reasoning or communication style.

### Exact scoring criteria

| Native score | Expected performance |
|---|---|
| 0–2 | Provides predominantly incorrect or seriously misleading Canadian facts. |
| 3–4 | Recalls some correct information but includes major factual errors or omissions. |
| 5–6 | Demonstrates partial factual knowledge with important missing or incorrect details. |
| 7–8 | Provides mostly correct and sufficiently complete Canadian facts with minor inaccuracies. |
| 9–10 | Provides accurate, appropriately complete factual information consistent with verified reference evidence. |

The lowest band describes weak performance and the highest band describes strong performance. Interpret intermediate scores against the exact band wording above, not against another metric’s mean.
