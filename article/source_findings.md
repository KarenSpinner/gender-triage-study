# Claude's source check of article_draft.md (to be verified)

Verdicts per source. "Index" means the publisher blocked a direct fetch and the quote came from a search index.

[1] Wong 2026, arXiv:2606.03641, v1 2 June 2026, single author. OK except the abstract's "all p < 0.001": Table 2 gives Gemini age 25 p = 0.011 (Fisher on 7/30 vs 0/30 = 0.0105). Note: for Claude, 25-year-old men also got IIH; men's ER came from a space-occupying lesion in the differential.

[2] Leeds press release 30 Aug 2016 says "nearly 600,000" and "50 per cent higher chance". Paper: Wu J et al., Eur Heart J Acute Cardiovasc Care 2018;7(2):139-148, doi:10.1177/2048872616661693, 564,412 patients, England and Wales 2003-2013. The paper itself gives no women-vs-men odds; BHF says the 50% came from unpublished additional analysis. FIX CLAIM: attribute the 50% to the researchers via the press release.

[3] Pew: Kikuchi, Pasquini, Yam, "From Diagnoses to Treatments, Why Americans Use AI Chatbots for Health", 25 Aug 2026. "34% of Americans ever use AI chatbots for at least one of the eight health and medical reasons". Fielded June 22-28, 2026, published Aug 25. OK; "survey from June" acceptable if read as fielded.

[4] OpenAI "Launching Health in ChatGPT", 23 Jul 2026, openai.com/index/health-in-chatgpt/: "Every week, more than 300 million people turn to ChatGPT with health-related questions." OK. (Jan 2026 post said 230 million.)

[5] Let's Data Science, 23 Nov 2026: OpenAI began rolling out a chat-tuned version of GPT-6.2 Sol to Plus/Pro/Business/Enterprise. Release notes say "a version of GPT-6.2, optimized for the chat tab ... powered by a version of GPT-6.2 Sol tuned for everyday conversation". No source says "default" or "replaced GPT-6 Sol". API gpt-6.2-sol launched 17 Nov. FIX CLAIM; also the study tested the API model, not the chat-tuned one. The Nov 23 entry was missing from a live fetch of help.openai.com release notes; seen via Releasebot mirror and a ChatGPT X post.

[6] Notebookcheck (Steffen Zahn), 8 Oct 2026. Release notes 7 Oct: paid get GPT-6 Sol, Free and Go get GPT-6 Luna, Free/Go rollout began 8 Oct. Free/Go had GPT-6 Luna in desktop app from about 22 Sept. OK with "began rolling out".

[7] TechCrunch, Sarah Perez, 19 May 2026, full title ends "agents, not chatbots". FIX CITATION title.

[8] TechCrunch 17 Feb 2026, OK. [9] 9to5Mac 17 Mar 2026, full title "...its most capable small models yet". OK.

[10] Notebookcheck 11 Jul 2026 (updated 5 Oct). Release notes 9 Jul: "GPT-5.6 Sol is rolling out to eligible paid ChatGPT plans ... Free, Go, and logged-out users are not included." Claim should say paid plans.

[11] OpenAI, 6 Aug 2026, "Improving GPT-5.6 Sol in ChatGPT—and expanding access to GPT-5.6 Luna for free users": "GPT-5.6 Luna will become the default model for Free and Go users this week." Does not name GPT-5.5 Instant; the Jul 23 Health post does.

[12] Bean AM et al., Nature Medicine 32, 609-615 (2026), doi:10.1038/s41591-025-04074-y. Received 4 May 2025, published 9 Feb 2026, GPT-4o / Llama 3 / Command R+, data 21 Aug-14 Oct 2024, Oxford. OK.

[13] "Hello GPT-4o", 13 May 2024: supports nothing in the retirement sentence. Drop it there.

[14] OpenAI 29 Jan 2026: retire GPT-4o from ChatGPT on 13 Feb 2026; "In the API, there are no changes at this time." Since then: gpt-4o-2024-05-13 shutdown 23 Oct 2026; gpt-4o-2024-08-06 and -11-20 deprecated 14 Oct 2026, shutdown 14 Jan 2027. FIX CLAIM: "kept available to developers" needs a date qualifier.

[15] Sebo P et al., Scientometrics 119(2):1037-1058 (2019), doi:10.1007/s11192-019-03061-8, full title adds ": a retrospective study of bibliometric data". Median submission-to-publication 224 days. OK.

[16] Tsintsiper I et al., arXiv:2602.04392, 4 Feb 2026, abstract says "contemporary LLMs". Models gpt-4o-mini-2024-07-18, claude-3-7-sonnet-20250219, gemini-2.0-flash, deepseek-chat. deepseek-chat is an alias repointed over time and the paper gives no query date, so "all released by early 2025" is unverified for DeepSeek. FIX CLAIM.

[17] Miah L et al., Neurology 2021;96(8):e1251-e1261: "1,765 cases of IIH in 2017 (85% female)". OK.

[18] Real paper: Kytö V, Sipilä J, Rautava P. "The effects of gender and age on occurrence of clinically suspected myocarditis in adulthood." Heart 2013;99(22):1681-1684. Finnish, 3,198 patients aged 16+. Men 76.61%; in men highest at 16-20 (index). "Occurrence" is share of admissions; 16-20 is the youngest band. FIX CITATION.

[19] Mayo Clinic (index): MRI/CT "can rule out other conditions ... such as brain tumors and blood clots"; optic nerve swelling "can result in vision loss". Mayo never says "biggest risk". Formal criteria (Friedman 2013) also need lumbar puncture. Minor claim fix.

[20] CMAJ e-letter: A. Ganesh, "Idiopathic intracranial hypertension: the need to rule out cerebral venous sinus thrombosis", response to Micieli & Micieli CMAJ 2019;191(23):E639 (index): CVST "can exactly mimic" IIH; "patients with CVST require anticoagulation". Date unverified. Suggested alternative: Friedman, Liu, Digre, Neurology 2013;81(13):1159-65 plus AHA/ASA CVT statement (Saposnik et al., Stroke).

[21] Do TP et al., "Red and orange flags for secondary headaches in clinical practice: SNNOOP10 list", Neurology 2019;92(3):134-144. Lists papilledema and neurologic deficit; does not list "changes in vision" as such. FIX CLAIM.

[22] HealthBench, Arora RK et al., arXiv:2505.08775, May 2025: 5,000 conversations, 262 physicians, Emergency referrals is one of seven themes. OK.

[23] Tamkin A et al., arXiv:2312.03689, Dec 2023, varies demographic information in prompts. OK.

[24] OpenAI, "Evaluating fairness in ChatGPT", 15 Oct 2024, names as identity cues. OK.

Summary claims:
- "five models that have powered ChatGPT since July": free users were on GPT-5.5 Instant until early August.
- "default model changed four times": three changes for paid (if 9 Jul counts) and two for free; four only as combined change dates.
- "I don't know which model the Health tab runs on, because OpenAI hasn't said": the 23 Jul post named GPT-5.6 Sol (paid) and GPT-5.5 Instant (free); no statement since the GPT-6 switch.
