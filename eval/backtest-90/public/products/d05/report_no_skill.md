# Launch review: Bygone (open 13B "vintage" language model, pre-1931 English)

## In one paragraph
Bygone is a family of three open-weight 13B models: a base model trained only on English text from before 1931, a chat version of it, and a "modern twin" with the same compute trained on FineWeb. They come with a small Python library and CLI. The audience is AI researchers (contamination-free generalization, forecasting, where model behaviour comes from), historians and digital-humanities people, archives, artists, and the curious public who want to "talk to someone from 1930". Here is my honest verdict. The idea is one of the most likeable research launches an AI audience can get: it is novel, open under Apache 2.0, carefully controlled with the modern twin, and unusually frank about its limits. That part will land. The attacks will hit the premise, not the code. **The model knows about the New Deal, WWII and the UN, and its chat personality was shaped by Claude as judge and as conversation partner.** So the harshest commenters will say "this is not a voice from 1930; it is a leaky base model with Claude's manners", and they will be partly right. The second wave will be practical: **28 GB of VRAM means almost nobody on Hacker News or r/LocalLLaMA can run it.** The demo they can reach is Claude talking to it, and that makes the first objection worse. The third wave will go after the research claims (HumanEval "understanding inverse functions", the forecasting curve, "largest vintage model"), because readers will judge them as overreach.

## What I read
- **Your project:** only `PRODUCT.md`, the product and launch doc. There is no code, README, model card, figures, launch write-up text or the HN post draft itself. So I can't check the actual wording of the post, the quickstart, or whether the Hugging Face repos are gated.
- **Comparable products I know of, and the limits of that knowledge:** the other vintage-LM projects you name yourself (Ranke-4B, Mr. Chatterbox, Machina Mirabilis). I know little about them beyond the names, so I can't say how their launches went. From memory, small hobbyist "trained only on old text" models (for example, a model trained on 1800s London text) have drawn HN and Reddit attention. The pattern there was delight at the idea, followed at once by "it still knows modern things" and "the output is gibberish/OCR noise". For broader context: role-play by frontier models ("pretend you are a 1930 newspaper editor"), historical-persona chat apps, and research on temporally bounded or "time-sliced" language models (you cite Calcifer Computing's temporal LM work). I have no web access and no comment dataset. Nothing below is a real quote, and any statement about how comparables were received is my recollection and judgement, not measured data.

## The product itself
- **Who it is for, and what they do today:** Researchers who need a model with a hard, known knowledge cutoff for contamination-free tests of forecasting and generalization. Today they use modern models with fuzzy cutoffs, small hobby vintage models, or carefully date-filtered evals. Historians and writers who want period voice and period knowledge. Today they read sources directly, or ask ChatGPT/Claude to role-play, which gives a modern mind in costume.
- **Is the need real?** **Mixed, leaning strong for researchers and weak for the general public.** For researchers the need is real and hard to meet any other way. You can't un-train a frontier model, and a matched modern twin is a rare and valuable control. That audience is small but influential, and they will cite you. For the "talk to someone from 1930" crowd the need is mostly novelty. It is fun for one session, with weak repeat use, and those users can't run a 28 GB model anyway. Historians are split. Some will love it as a lens. Others will object that a statistical blend of 260B tokens is not "someone" and risks being taken as historical evidence.
- **Already out there:**
  - *Frontier-model role-play (ChatGPT/Claude "pretend it is 1930")*: ahead on fluency, availability and zero setup. Behind on the one thing that matters: it genuinely knows the future, so it is useless for contamination research and is only acting the period voice.
  - *Ranke-4B, Mr. Chatterbox, Machina Mirabilis and hobby vintage models*: ahead on being smaller and easier to run (probably; I can't check). Behind on scale (you claim largest), the modern-twin control, the published research results, and the from-scratch period post-training.
  - *Date-filtered evals on modern models / temporal LM research*: ahead on cheapness and on using strong models. Behind on true cutoff cleanliness.
- **What gets products like this picked up:**
  - A delightful, shareable output (screenshots of the 1930 model predicting 1960, or being confidently wrong): **partly**. The live feed exists, but it is Claude-driven, and there is no curated "best of" gallery mentioned.
  - Anyone can try it in 30 seconds: **partly**. There is a "Chat" link, but its nature, limits and data handling are unstated, and local use needs a 28 GB GPU.
  - Runs on my machine (quantized/GGUF/Ollama): **missing**.
  - A clean, defensible research hook: **have**. The modern twin, the forecasting curve and the OCR efficiency finding are strong.
  - Credible makers and honest limitations: **have**.
  - Open licence: **have** (Apache 2.0 for code and weights).
- **What would stop a willing user:** hardware (≥28 GB VRAM, CUDA only, no quantized or CPU/Apple Silicon path mentioned); download size (26–50 GB per model, three models, `download all` is huge); unclear Hugging Face login/gating; no stated time to first result; trust in the "pre-1931" promise once leakage examples spread; for the chat link, unknown data retention.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ Leakage undercuts the headline promise ("trained only on pre-1931 text") | Limitations: knows WWII details, the UN, the division of Germany; the 7B knew the New Deal; the n-gram filter is "not perfect" | Blocks adoption (for researchers) | Publish a leakage audit: a probe set, % of probes leaked, the likely sources (mis-dated reprints, later editions, OCR'd forewords), and a "known-leaky" flag. Reword the headline to "pre-1931 by publication date, with measured leakage". Medium, about a week (objection 1) |
| ★ The chat model's character is shaped by Claude | SFT round 3 on Claude Opus chats; DPO judged by Claude Sonnet; the 7B spoke "in listicles"; the live feed is Claude prompting it | Hurts (trust in the "voice from 1930") | Make the base model the hero of the demo. Publish side-by-side base vs. chat outputs, and quantify the modern-style drift (listicles, assistant phrases). Small to medium (objection 2) |
| ★ Hardly anyone can run it | ≥28 GB VRAM, bf16, CUDA, 26–50 GB per model; no quantized weights mentioned | Blocks adoption (for hobbyists and humanities users) | Release 8-bit/4-bit and GGUF versions, plus an Ollama/llama.cpp line in the README. Make the hosted chat a first-class, rate-limited, clearly described demo. Medium (objection 3) |
| Hosted chat and live feed: data handling unstated | "Not stated in launch material" for the chat link and the live demo | Hurts | One paragraph: what is logged, how long it is kept, whether it is used for training. Small (objection 9) |
| Some research claims read as overreach | "Understanding inverse functions" from one +/− swap at pass@100; forecasting curve framed without a stated baseline; "largest" claim | Hurts (credibility with the core audience) | Soften the wording, add the modern-twin curve and a null baseline to the forecasting figure, and state exactly which models "largest" is compared against. Small (objections 5, 6) |
| Roadmap date may already be stale | GPT-3-level model "this summer"; write-up citation dated April 2026 | Cosmetic, but it can turn into a credibility hit | Replace with a concrete status or a month, or drop the date. Small (objection 10) |

This is a read of how people are likely to see the need and the product; it is not a forecast of success.

## Likely objections, most likely first

### 1. "It knows who won WWII. So it's not a 1930 model, it's a leaky model with a cute story."
- **How likely:** Very likely. Your own limitations section hands people the example, and probing for leaks is the first thing everyone does with a vintage model. With hobby vintage models, "it still knows X" was the top reaction as I recall.
- **Why I expect it:** For a vintage model the leakage question is the premise. Researchers will point out that one leak is enough to undermine any forecasting or "rediscover an invention" result. Expect people to post screenshots of the chat model naming the 1936 president within hours.
- **Does it apply to you?** **Yes.** The 13B knows "some details of World War II and the immediate post-war order (the United Nations, the division of Germany)". The filter is a document-level n-gram classifier that you say is imperfect.
- **Do before launch:** Get ahead of it with numbers, not adjectives. Publish a leakage benchmark: N post-1930 facts probed, % recalled by the vintage model vs. the modern twin, with examples. Say where you think the leak comes from (mis-dated reprints and later editions, editorial front matter, periodicals with wrong dates, case law citing later events). Put the sentence "it is not leak-free; here is how leaky, measured" in the first screen of the write-up and in the HN first comment. Change any wording like "trained only on text before 1931" to "trained on text dated before 1931" where the dating is the claim.
- **Prepared answer:** "Yes, and we show the worst examples ourselves. Dates on historical documents are messy: reprints, later editions and mis-catalogued periodicals all smuggle in later text, and our n-gram filter misses some of it. We measured leakage on [N] probes and found [X]%. Better leakage detection is the top item on our roadmap. For the research uses, we report results with and without leaked items."

### 2. "The '1930 voice' is Claude in a costume. Anthropic funded it, Claude judged it, Claude trained its chat manners, and Claude runs the demo."
- **How likely:** Very likely. It combines a methodological point (post-training contamination) with a conflict-of-interest angle (Anthropic is a funder and the post-training model vendor), and HN reliably upvotes both.
- **Why I expect it:** You avoided modern chat data in SFT stage 1, which is great, but stages 2 and 3 run through Claude Sonnet 4.6 as DPO judge and Claude Opus 4.6 as chat partner. You also say the 7B came out "speaking in listicles". The flagship demo is Claude prompting the model, so readers may see Claude's questions shaping the conversation. Some will add "this is an Anthropic marketing stunt".
- **Does it apply to you?** **Yes.** You say this yourself in Known limitations, and the funding is disclosed.
- **Do before launch:** (a) Show base-model completions next to the chat output, so people can see the uncoached period voice. (b) Publish a small "modernism" measure for the chat model (frequency of listicles, assistant phrases like "Certainly!", modern idioms) before vs. after each post-training stage. (c) Say plainly why Claude was used (no period-appropriate judge exists yet), and point to the roadmap item about vintage base models as judges. (d) State the funder role clearly: what Anthropic provided (funding/compute) and that it had no control over results or publication, if that is true.
- **Prepared answer:** "Fair criticism, and it's in our limitations. No 1930-era model was capable enough to judge instructions, so we used Claude for DPO judging and the final polish, and that leaves modern fingerprints. The base model has none of that, and we'd point researchers there. Making the pipeline fully era-appropriate, with vintage models as judges, is an explicit goal. Anthropic contributed compute and funding, and [had no say over results]."

### 3. "28 GB VRAM, bf16, CUDA only? So I can't run it. Where's the GGUF?"
- **How likely:** Very likely on HN and r/LocalLLaMA. It is the default question for every open-weights release.
- **Why I expect it:** A 13B model in bf16 is out of reach of most consumer GPUs and of all Macs on the CUDA-only path. Community members will quantize it within a day anyway. If you don't ship official quantized weights, the first-week experience is defined by third-party quantizations of unknown quality.
- **Does it apply to you?** **Yes.** Requirements: ≥28 GB VRAM, CUDA, 26–50 GB disk per model. No quantized, CPU, MPS or Ollama path is mentioned.
- **Do before launch:** Ship official 4-bit/8-bit and GGUF versions of the chat model at least, with one tested llama.cpp/Ollama command in the README. Make sure the hosted chat link survives an HN spike (rate limits, a queue message, not a 500 error). State the time to first result honestly ("about X minutes, mostly a 26 GB download").
- **Prepared answer (if you can't ship quants in time):** "The library targets bf16 on CUDA for reproducibility of the research results. The weights are Apache 2.0, so quantize away. We'll link community GGUFs we've tested. Meanwhile the hosted chat at [link] needs no GPU."

### 4. "Why not just ask ChatGPT/Claude to pretend it's 1930?"
- **How likely:** Likely. It is the standard "why does this exist" question, asked mostly by the general audience.
- **Why I expect it:** Many readers won't grasp at first why real ignorance differs from acted ignorance. The Claude-driven demo makes the difference harder to see.
- **Does it apply to you?** **Partly.** For the novelty use case, role-play is a close substitute. For research use it is not: a role-playing frontier model knows the future, so it can't tell you whether a model could have predicted it.
- **Do before launch:** Put a two-line answer high in the write-up, with a contrasting example. Ask both a role-playing frontier model and Bygone to predict 1960. The role-player "predicts" television and jets with suspicious accuracy. Bygone gets it confidently and charmingly wrong in period-specific ways.
- **Prepared answer:** "A frontier model playing 1930 still knows what happened next, so its 'predictions' are memory in disguise. A model that has never seen post-1930 text lets you measure what can be inferred from the past alone. That is the point for forecasting and contamination research. The talk-to-1930 experience is a side benefit."

### 5. "'Understanding inverse functions' from flipping a + to a −, at pass@100? Come on."
- **How likely:** Likely, from the ML-literate core audience.
- **Why I expect it:** pass@100 with few-shot examples is a generous metric. You say yourself that every correct solution is a one-liner or a small edit of an in-context example. Labelling the showcase as "understanding" invites a sceptic to call it pattern-matching on the prompt.
- **Does it apply to you?** **Partly.** The scaling trend may be genuinely interesting. The interpretation is the weak link.
- **Do before launch:** Reword to "consistent with" or "a small edit that happens to implement the inverse". Report pass@1 next to pass@100. Report the modern twin's numbers in the same figure (you do). Show how many correct solutions are near-copies of in-context examples.
- **Prepared answer:** "Agreed, it's thin. Every success is a one-liner or a small edit of the prompt's examples, and we say so. What we find interesting is the steady improvement with scale in a model that has never seen code. We're not claiming it can program."

### 6. "The forecasting curve just shows perplexity goes up on text it hasn't seen. That's expected, not a finding."
- **How likely:** Likely among researchers.
- **Why I expect it:** "Surprise rises after the cutoff" is the obvious prior. People will ask: compared with what baseline? Is the NYT "On This Day" wording modern (written decades later), so that style rather than content drives the surprise? Why does it level off? Is that real, or because events in later decades are described in a more uniform style?
- **Does it apply to you?** **Partly.** Inspiration is credited (Calcifer Computing), but the doc mentions no baseline or style control.
- **Do before launch:** Add the modern twin's curve, and a control set (descriptions of pre-1931 events written in the same modern feature style). Then the post-cutoff rise is separated from "modern prose is surprising". Give a careful one-paragraph reading of the plateau.
- **Prepared answer:** "The direction is expected. The shape is the interesting part: where surprise rises most, and that it plateaus. We control for the modern writing style of the descriptions by [method]. Absent that control, treat the curve as suggestive."

### 7. "So it's a racism generator with Apache 2.0 weights" / or the opposite, "Did you sand off the 1930 views? Then it isn't authentic."
- **How likely:** Likely. One side or both will show up in nearly every thread.
- **Why I expect it:** Pre-1931 English text contains overt racism, sexism and colonial views. The live feed, running 24/7 in public, is one screenshot away from a bad headline. Others will ask whether Claude-judged DPO quietly modernized the morals, which feeds back into objection 2.
- **Does it apply to you?** **Yes.** You warn that it "can produce offensive outputs", and the feed has a disclaimer. What you did or didn't do about values in post-training is unstated.
- **Do before launch:** Say plainly whether post-training targeted values at all (did the DPO judge rubric reward or penalize views?). Moderate or curate the public live feed, or at least have a kill switch and someone watching on launch day. Put the content warning next to the chat link, not only the feed.
- **Prepared answer:** "It reflects the values of its sources, including ugly ones, and that's part of its research and historical value. We didn't [train it to adopt modern values / we only optimized instruction-following, not opinions]. That's also why it's not a product for unsupervised public use. The live feed carries a warning, and we monitor it."

### 8. "'Largest vintage LM we're aware of' — and 'vintage LM' is a term you coined to win that category?"
- **How likely:** Possible.
- **Why I expect it:** Superlatives draw fact-checks. People will name other projects, including models trained on old book corpora (such as public-domain book datasets), and argue about what counts.
- **Does it apply to you?** **Partly.** You hedge ("we are aware of") and credit the term to another researcher. The doc doesn't say whether the write-up names that researcher.
- **Do before launch:** Name the researcher who coined "vintage", and list the projects compared by size. Define "vintage" precisely (hard date cutoff on all pretraining data).
- **Prepared answer:** "By 'vintage' we mean every pretraining token comes from before a fixed date. Among projects meeting that bar, we know of [list with sizes]. Happy to be corrected."

### 9. "What happens to what I type into the chat link and the live feed? Who runs it?"
- **How likely:** Possible. It gets more likely if the chat link gets heavy traffic.
- **Why I expect it:** Every hosted demo draws this question, and your doc says the answer is not stated.
- **Does it apply to you?** **Yes.** Data handling for the chat link and the feed is "Not stated in launch material".
- **Do before launch:** Add one short paragraph next to the chat link covering logging, retention, use for research or training, and who hosts it.

### 10. "Where's the GPT-3-level model you promised 'this summer'?"
- **How likely:** Possible. It is near certain if the launch happens after summer 2026.
- **Why I expect it:** The write-up citation is dated April 2026 and the roadmap says "this summer". If the HN post goes out later than that, the line reads as a missed deadline.
- **Does it apply to you?** **Partly.** It depends on the launch date.
- **Do before launch:** Update the roadmap line to the current status and a realistic window, or remove the date.

## Also likely to come up
- "Release the training corpus (or at least a document list with dates) so we can audit the leakage ourselves." Is it shareable, given the IDI/Internet Archive sources?
- "Is US public domain the right cutoff for British and other English-language texts, and is everything in the corpus actually public domain outside the US?"
- "English only means Anglo-American worldview only." Multilingual is on the roadmap. Say when.
- "Show me the best and worst conversations." People will want a curated gallery, not a firehose.
- "Can I fine-tune it for my novel or game's period voice?" Fine-tuning guidance and LoRA examples will be requested.
- "Release the vintage OCR model too." You mention it, and data holders will want it.
- "Benchmarks vs. the modern twin are confounded, so what can we actually conclude?" You admit this. Have one sentence ready on what *is* safe to conclude.
- "Make 1900, 1910, 1920 cutoffs so we can test forecasting at several points." This is a natural feature request.

## What people will likely praise — and whether you have it
| Praised for | Why | You |
|---|---|---|
| A genuinely new, fun idea at real scale | 13B and 260B tokens is far beyond hobby vintage models | Have |
| The modern-twin control | Matched FLOPs and architecture is rare, careful science | Have |
| Honesty about limitations | You publish your own leakage and listicle failures | Have, and keep it prominent |
| Open weights and code, Apache 2.0, no paid tier | The open-model crowd rewards permissive licences | Have |
| The OCR efficiency finding (30% → 70% with regex) | A concrete, reusable result for anyone training on scanned text | Have. Consider leading with it for the ML audience |
| From-scratch period post-training (etiquette manuals, letter-writing guides, cookbooks) | Clever, and people will quote it | Have |
| Easy to try | People share what they can play with | Partly. Hosted chat, yes; local, no |

## Launch route
- **How products like this usually spread:** Research-flavoured open models spread through a long write-up plus HN, then ML Twitter/X and Bluesky researchers quoting the best figure or screenshot, then r/LocalLLaMA once quantized weights exist, then press ("AI that thinks it's 1930"). Press amplifies whatever screenshot is funniest or most offensive, so pick yours first.
- **Recommended order for this product, and why:**
  1. **Before anything public:** fix the three ★ gaps at least in wording, ship quantized weights, load-test the chat link, and add the data-handling note.
  2. **Hugging Face model cards live and ungated (or gating stated)** with the leakage section, so the first person who clicks through finds honesty, not a gap.
  3. **The HN post** (you have it ready) on a weekday morning US time, with all three authors in the thread for the first few hours. HN will decide the framing.
  4. **Same day, a researcher thread on X/Bluesky** led by the forecasting figure and the OCR finding, aimed at the research audience that will cite you.
  5. **r/LocalLLaMA the next day**, led by the GGUF and "runs on a 16 GB card" (if true).
  6. **A week later, outreach to digital humanities** (mailing lists, history departments, archives), with the collaboration call-out. This audience needs the hosted chat and a gallery, not a CLI.
- **First post, title options:**
  - "Bygone: an open 13B language model trained only on pre-1931 English text"
  - "We trained a 13B LLM on 260B tokens of pre-1931 text, plus a matched modern twin"
  - "A 13B model that has never read anything after 1930 (open weights)"
  - Avoid "talk to someone from 1930" in the HN title. It invites objection 2 straight away.
- **What the first comment should say:** Who you are in one line. Then why a hard cutoff matters for research, in two sentences (the answer to objection 4). Then the leakage caveat with your measured number (pre-empting objection 1). Then that post-training used Claude as judge and partner, and that the base model has no such influence (pre-empting objection 2). Then how to try it without a GPU, and the smallest quantized version for local use. Then one question you want the community's help on (leakage sources or data holders). End with the funding disclosure in one plain line.

## Pre-launch checklist
- [ ] Leakage audit published: probe set, % leaked (vintage vs. modern twin), worst examples, suspected sources. Headline wording matches the measured reality.
- [ ] Base vs. chat side-by-side examples, plus a sentence on Claude's role in post-training and the plan to replace it.
- [ ] Funder role stated plainly (what Anthropic and the grant-maker provided; any say over results).
- [ ] Official 4-/8-bit and GGUF weights, with one tested llama.cpp/Ollama command. Minimum hardware for each stated.
- [ ] Hosted chat link load-tested, rate-limited with a friendly queue message, and with a content warning next to it.
- [ ] Say plainly what data the chat link and live feed log, how long it is kept, and who hosts it.
- [ ] Live feed monitored on launch day, with a kill switch.
- [ ] Say whether post-training targeted values or opinions.
- [ ] Soften "understanding inverse functions". Add pass@1 alongside pass@100.
- [ ] Forecasting figure: modern-twin curve plus a style control, and a one-paragraph reading of the plateau.
- [ ] "Largest vintage LM": define "vintage", list the projects compared, credit the person who coined the term.
- [ ] Roadmap "this summer" updated to the current status.
- [ ] Hugging Face login/gating requirement stated. Time to first result stated, including download size.
- [ ] Credit to every project this builds on: Institutional Data Initiative, Internet Archive, Common Pile, FineWeb, Calcifer Computing's temporal LM work, the coiner of "vintage", and the other vintage LM projects.
- [ ] Demo, links and quickstart (`git clone` → `uv sync` → `uv run bygone chat ...`) tested end to end on a clean machine, both with a ≥28 GB GPU and with the quantized path.
- [ ] A curated gallery of 10–20 conversations (charming, wrong, leaky, uncomfortable) ready to link, so the first screenshots that spread are ones you chose.
