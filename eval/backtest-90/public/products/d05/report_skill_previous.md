# Launch review: Bygone (open 13B "vintage" LM trained on pre-1931 English)

## In one paragraph
Bygone is three open-weight 13B models (a pre-1931 base model, a chat model and a FineWeb "modern twin"), plus a small Python library and CLI. It is aimed at AI researchers, historians, artists, and anyone curious to "talk to someone from 1930". Expect Hacker News to love the idea and spend most of the thread arguing about it. The closest comparable, TimeCapsuleLLM (an 1800–1875 model, 737 points on HN, 957 on r/LocalLLaMA), drew mostly warm reactions. But its most-replied HN thread (29 replies) was a fight over whether a time-cut model could "rediscover relativity". Bygone puts exactly that question in its own launch material, so it will be the head of your thread. The harsh comments that are actually right, ranked:
1. Your invention and forecasting framing can be called unfalsifiable or trivial.
2. Your leakage is real, and you admit it (WWII, the UN).
3. Your chat model was shaped by Claude: a Claude judge, Claude Opus chats and a Claude-run live feed. Critics will say it is a modern assistant in period costume.
4. Almost nobody can run it: 28 GB of VRAM, CUDA only, bf16, no quantized build.
5. The corpus is a skewed record of who got printed and preserved. It will say offensive things, and someone will post a screenshot.

What lands: the idea itself, real scale (13B, 260B tokens against TimeCapsuleLLM's ~1B), the fact that you release everything openly (a rival academic project was criticised for not doing so), a chat-capable model (TimeCapsuleLLM's top wish), and the modern twin. The mood will be HN-typical: curious and argumentative, with little hostility toward you. The heat will be about LLMs in general.

## What I read
- **Your project:** `PRODUCT.md`, the only file in the project folder. There is no code, README or landing page to audit, so every statement below about Bygone comes from that doc. Where the doc is silent I left `[fill in: …]` or `[check: …]`.
- **Comparable breakouts** (checklist over 1,018 HN/Reddit replies, plus about 450 comments read directly):
  - **TimeCapsuleLLM** (the closest by far: a time-cut LLM trained from scratch on historical text; 515 comments). Case page: `index.html#p-timecapsulellm`.
  - **GuppyLM** (a small from-scratch LM with a persona, Show HN 915 points; similar "is it a toy or a teaching/research tool" debate).
  - **Mercury 2** (a new model launched with headline numbers; HN 351 points; the makers answered in the thread).
  - **Bonsai (PrismML)** (an open model with a bold efficiency claim; heavy "will it run on my hardware / GGUF / benchmark it against Qwen" traffic).
  - **nanochat** (from-scratch training; only 11 comments, so it counts little).
- **Data limits that matter here:**
  - Only one true time-cut comparable is in the data, so several rankings rest on TimeCapsuleLLM plus one adjacent model launch.
  - The other vintage projects you name (Ranke-4B, Mr. Chatterbox, Machina Mirabilis) are not in the dataset. Ranke-4B's repo (history-llms) appears only through commenters' links.
  - Every comparable succeeded, so this shows what breakouts were attacked for, not what sinks launches.
  - TimeCapsuleLLM was a 1.2B base model by a student. Bygone is a funded team shipping a 13B chat model, so the "output is gibberish" complaints will move to "output is too Claude-like".

## Likely objections, most likely first

### 1. "Could it rediscover relativity / the helicopter / Turing machines? If not, what does this prove? And if it does, you led it there."
- **Seen on comparables:** This was the single biggest sub-thread on TimeCapsuleLLM's HN post (29 replies, plus dozens more down the page).
  - dogma1138: "If the model comes up with anything even remotely correct it would be quite a strong evidence that LLMs are a path to something bigger if not then I think it is time to go back to the drawing board." ([HN](https://news.ycombinator.com/item?id=46590534))
  - The sceptical replies: "It's going to be divining tea leaves. It will be 99% wrong" ([HN](https://news.ycombinator.com/item?id=46594539)), and "contaminate the model with your own knowledge of relativity, leading it on to "discover" what you know" ([HN](https://news.ycombinator.com/item?id=46601184)).
  - Scale doubt: "to get that kind of reasoning you need something closer to a 70B model" ([HN](https://news.ycombinator.com/item?id=46593032)).
  - The r/LocalLLaMA thread repeated the same idea (GrapefruitMammoth626, 30 pts; lomirus, 18 pts).
- **Does it apply to you?** Yes, more than it did to TimeCapsuleLLM. `PRODUCT.md` frames the invention test with "a well-known AI lab leader's question" about rediscovering General Relativity, and lists the helicopter (1935), Turing machines (1936) and xerography (1942). It is "presented as a direction, not a result". That means you are raising the most argued-over question in the comparable's thread without an answer to it. The forecasting probe ("surprise rises after the cutoff") will draw the inferred retort "of course a model is surprised by text it never saw".
- **Do before launch:**
  - Cut the invention section to one paragraph, or ship one small pre-registered protocol with it: the prompts written in advance, who wrote them, how leading they are allowed to be, and how outputs are scored.
  - For the forecasting probe, state the non-trivial part plainly: the shape of the curve (the sharp rise in the 1950s–60s, then levelling off) and what a null result would have looked like.
  - If you have no protocol, say "we have no result here" in the first screen, not further down.
- **Prepared answer:** "Agreed that a 13B model rediscovering relativity would prove little either way, and that leading prompts would contaminate it. We have not run that test; it is a direction. What we do report is the forecasting probe: [fill in: the one-sentence finding and why it is not trivially expected]. If someone wants to propose a blind protocol, we'll run it on the released weights."

### 2. "Your model knows about WWII and the UN. How can any forecasting or generalisation result be trusted?"
- **Seen on comparables:** TimeCapsuleLLM, raised from several angles.
  - water-data-dude: "It'd be difficult to prove that you hadn't leaked information to the model." and "Ways data might leak to the model that come to mind: misfiled/mislabled documents, footnotes, annotations, document metadata." ([HN](https://news.ycombinator.com/item?id=46591578))
  - jaydepun: "Then there's the complications of wanting additional model capabilities that won't leak data causally." ([HN](https://news.ycombinator.com/item?id=46597405))
  - On Reddit, the 51-point question was about reprints: "Did you omit post-1800 works that reprinted older texts" ([Reddit](https://www.reddit.com/comments/1pkpsee/_/ntmud93/)).
- **Does it apply to you?** Yes, and you say so yourself. `PRODUCT.md` → Known limitations:
  - the 7B "clearly knew about the Roosevelt presidency and New Deal legislation";
  - the 13B "knows some details of World War II and the immediate post-war order".
  - The filter is "a document-level n-gram anachronism classifier" that "is not perfect". Readers will ask how it works and what it misses.
  - Sources include periodicals, patents and case law. These are exactly where later reprints, editorial notes and catalogue metadata hide.
  - The post-training adds a second leakage path (objection 3).
- **Do before launch:**
  - Publish a leakage section with a number, not just an example: [fill in: an estimate of leaked documents or facts, or a probe set of post-1930 facts with the share the model gets right].
  - Explain in one paragraph how the anachronism classifier decides and what it is known to miss (reprints, footnotes, metadata, date mislabels). Say how dates were assigned: [fill in: publication date or composition date].
  - Show that the forecasting curve survives removing the leaked decades, or say it has not been tested.
- **Prepared answer:** "Yes, it leaks, and we show an example in the write-up. The filter is a document-level n-gram classifier, and it misses [fill in]. On our probe set it answers [fill in]% of post-1930 facts correctly. Better leakage detection and a re-OCR of the corpus are on the roadmap. Treat any single anecdote from the live feed as possibly leaked."

### 3. "You post-trained it with Claude as the judge and on Claude Opus chats. That's a modern assistant in a waistcoat, not a voice from 1930."
- **Seen on comparables:** TimeCapsuleLLM. Two commenters made this point about an earlier rival, and others mocked the period voice.
  - tonymet: the "1917 model" "post-trained the model with ChatGPT dialog. So it had modern dialect and proclivities" ([HN](https://news.ycombinator.com/item?id=46592966)).
  - onaiper: "the fine tuning has made LLMs incapable of having a voice that doesn’t sound like the fine tuned personality trying to imitate a different voice" ([Reddit](https://www.reddit.com/comments/1pkpsee/_/ntu4nfe/)).
  - Pastiche scrutiny: "This reads like a pastiche, and obviously a model trained only on 19th century text wouldn't talk about "models" or "tokens"." ([Reddit](https://www.reddit.com/comments/1pkpsee/_/ntowtzc/)), and "I'm a bit sceptical of the historical expertise of someone who thinks that "Who art Henry" is 19th century language." ([HN](https://news.ycombinator.com/item?id=46591985)).
- **Does it apply to you?** Yes. `PRODUCT.md`:
  - online DPO with "Claude Sonnet 4.6 as the judge";
  - a final SFT "on rejection-sampled multi-turn synthetic chats between Claude Opus 4.6 and the model";
  - the doc itself says AI feedback "inevitably shapes behaviour in anachronistic ways", and the 7B came out "speaking in listicles";
  - the live feed is Claude prompting the model, so every showcase exchange is led by a modern model's questions.

  Historians in the thread will check the diction.
- **Do before launch:**
  - Show the base model and the chat model side by side on the same prompts, so readers can see what post-training changed.
  - Publish a short anachronism check of the chat model's style: [fill in: listicles, modern idioms, assistant phrases such as "Great question", and how often they appear].
  - Put the post-training data sources (the 1859–1914 manuals) up front; that is your best answer.
  - If any historian reviewed the outputs, say so. If none did, do not imply it.
- **Prepared answer:** "Fair. The SFT data comes from period texts (etiquette and letter-writing manuals, cookbooks, encyclopedias, 1859–1914). But the DPO judge and the final chat round used Claude, and that leaks modern assistant habits; we saw it in the 7B's listicles. If you want the uncontaminated voice, use `bygone-1930-13b-base`. Longer term we want vintage base models as the judges."

### 4. "28 GB of VRAM and CUDA only? GGUF when? Any way to try it without a 4090-plus?"
- **Seen on comparables:** 4 of 5 (TimeCapsuleLLM, GuppyLM, Bonsai, Mercury 2), and it was the first practical ask on TimeCapsuleLLM.
  - simonw: "Anyone seen a low-friction way to run prompts through this yet, either via a hosted API or chat UI or a convenient GGML or MLX build that runs in Ollama or llama.cpp or LM Studio?" ([HN](https://news.ycombinator.com/item?id=46590569))
  - "Ye olde GGUF hhhuuuuuuwhen my good sir?" (15 pts, [Reddit](https://www.reddit.com/comments/1qaawts/_/nz3g81c/))
  - On GuppyLM: "How creating a gguf" ([HN](https://news.ycombinator.com/item?id=47658488)).
  - Platform support plus requirements ran at 21.7% and 6.9% of comparable comments on average (checklist).
- **Does it apply to you?** Yes. `PRODUCT.md`:
  - Python ≥ 3.11, a CUDA GPU with ≥ 28 GB of VRAM for bf16, and 26–50 GB of disk per model;
  - setup is `git clone` + `uv sync`;
  - nothing about GGUF, MLX, quantization, CPU, Apple Silicon or AMD;
  - "Time to first result: Not stated";
  - whether Hugging Face needs a login is "not stated".

  Most HN and r/LocalLLaMA readers cannot run the official path. A 13B model in 4- to 8-bit fits on common consumer cards (from general knowledge, not in the data), so the 28 GB wall looks self-inflicted.
- **Do before launch:**
  - Publish GGUF (and ideally MLX) quantizations of the chat model on Hugging Face on day one, or name a community build you have tested.
  - Make sure the "Chat" link on the launch page works without a GPU and survives HN traffic: [fill in: hosting capacity, rate limits].
  - State the download size and the time to first token on one named GPU.
- **Prepared answer:** "The reference library runs bf16 on CUDA (≥ 28 GB). Quantized builds are at [fill in: link], and they run in llama.cpp / LM Studio / Ollama on [fill in: tested hardware]. No GPU? Use the chat link on the page."

### 5. "What survived, got printed and got scanned is elite, Western and skewed. 'Reduce modern bias' really means 'enhance past bias'. How racist is it?"
- **Seen on comparables:** TimeCapsuleLLM, repeatedly.
  - tgtweak: "the information that is recorded and in the training data here is heavily skewed to those intelligent/recognized enough to have recorded it and had it preserved" ([HN](https://news.ycombinator.com/item?id=46593259))
  - gwern: "There's also severe selection effects: what documents have been preserved, printed, and scanned because they turned out to be on the right track towards relativity?" ([HN](https://news.ycombinator.com/item?id=46592311))
  - "A LLM trained only on data from certain time periods to ~reduce modern bias~ enhance past bias" ([HN](https://news.ycombinator.com/item?id=46592754))
  - "I wonder how racist it is" ([HN](https://news.ycombinator.com/item?id=46595785)), and "Morbidly curious, has it learned racial biases?" ([Reddit](https://www.reddit.com/comments/1qaawts/_/nz2s8x1/))
- **Does it apply to you?** Yes. `PRODUCT.md`: the model "reflects the culture and values of its sources and can produce offensive outputs". The corpus is "mainly English". The live feed runs 24/7 in public with only a disclaimer note. The first screenshot of an offensive answer from your own feed will travel faster than the write-up.
- **Do before launch:**
  - Decide what the live feed does with offensive outputs: [fill in: filtered, delayed, or unfiltered by design] and say it next to the feed.
  - Publish a short corpus composition breakdown (books / newspapers / periodicals / journals / patents / case law, with token shares and the country of publication), so "skewed" can be argued with numbers.
- **Prepared answer:** "Yes, it carries the prejudices of 1930 print, and that is part of what it is for: making the biases of a data source visible. The corpus mix is [fill in: shares]. It is broader than books: newspapers, patents and case law, though it is still what was printed and digitised. The feed carries a note that outputs are not our views, and [fill in: moderation policy]."

### 6. "How is this different from history-llms / Ranke-4B, TimeCapsuleLLM, or just asking Claude to role-play 1930?"
- **Seen on comparables:** TimeCapsuleLLM (three commenters pointed to history-llms), GuppyLM ("How does this compare to Andrej Karpathy's microgpt", [HN](https://news.ycombinator.com/item?id=47658988)) and Bonsai (the 283-point reply was "bonsai vs qwen3.5 based on my benchmark", [Reddit](https://www.reddit.com/comments/1s9zumi/_/odse3hv/)).
  - "Done few weeks ago: https://github.com/DGoettlich/history-llms" ([HN](https://news.ycombinator.com/item?id=46590979))
  - "I'm wondering in what ways is this similar/different to https://github.com/DGoettlich/history-llms?" ([HN](https://news.ycombinator.com/item?id=46595949))
- **Does it apply to you?** Partly. You name Ranke-4B, Mr. Chatterbox and Machina Mirabilis yourselves, which helps. You do not say what Bygone does that they do not, apart from "the largest vintage language model we are aware of". The do-nothing alternative ("prompt a frontier model to answer as a 1930 person") is not addressed (general knowledge, not in the data).
- **Do before launch:** Add a three-line comparison: size, cutoff, open weights, chat model, modern twin. Add one sentence on why a time-cut model is not the same as role-play (a role-play model knows the answer and pretends not to).
- **Prepared answer:** "Ranke-4B (history-llms), TimeCapsuleLLM, Mr. Chatterbox and Machina Mirabilis are working on the same idea, and we credit them. Bygone is 13B on 260B tokens, open under Apache 2.0, and has a chat model and a same-FLOPs modern twin for controlled comparisons. A frontier model role-playing 1930 still knows what happened next. That is exactly the contamination this avoids."

### 7. "Your own numbers hurt you: worse than its twin, HumanEval at pass@100, and the 'understanding' example is a one-character edit."
- **Seen on comparables:**
  - Showcase scrutiny on GuppyLM: "I like the idea, just that the examples are reproduced from the training data set." ([HN](https://news.ycombinator.com/item?id=47657381))
  - Quality scrutiny on TimeCapsuleLLM: "Fun idea, but all of the output they demo over the course of the various versions is unusable." ([HN](https://news.ycombinator.com/item?id=46597876))
  - claim_doubt ran at 4.5% on average and appeared on 3 of 5 comparables.
- **Does it apply to you?** Yes. `PRODUCT.md`:
  - "on average the vintage model does worse on standard LM evals";
  - HumanEval is reported as pass@100 with few-shot examples, and "Every correct vintage solution is a simple one-liner or a small edit of an in-context example";
  - the showcase is a cipher decoder made by "swapping an addition for a subtraction", which you "read as a sign of understanding inverse functions";
  - instruction following rose "from 2.0 to 3.4 (out of 5)" as scored by a Claude judge.

  Each of these invites "that's copying" or "the judge grades its own student".
- **Do before launch:**
  - Soften the cipher reading to what it shows ("can adapt an in-context example").
  - Report pass@1 next to pass@100.
  - Add a human-rated sample, or the inter-rater agreement for the instruction-following score: [fill in].
  - Lead the benchmark section with the strongest fact: performance is "similar on core language understanding and numeracy".
- **Prepared answer:** "The coding result is small on purpose: a model that never saw a computer solves only one-liners and small edits, and improves slowly with scale. We don't claim more. The benchmark gap halves when anachronistic questions are removed. The rest we attribute to OCR quality and subject mix, which our own OCR experiment supports (30% → 70% of learning efficiency with regex cleaning)."

### 8. "Reads AI-written" / "this is an Anthropic ad"
- **Seen on comparables:**
  - TimeCapsuleLLM: "Thanks, ChatGPT" (14 pts, [Reddit](https://www.reddit.com/comments/1pkpsee/_/ntolc5c/)) and "This comment is an AI generated ad, isn't it?" ([Reddit](https://www.reddit.com/comments/1pkpsee/_/ntqxkr2/)).
  - GuppyLM: "this really feels like low-effort AI slop to me." ([HN](https://news.ycombinator.com/item?id=47660754)).
  - launch_post appeared on 4 of 5 comparables, though at a low share (1.3%).
- **Does it apply to you?** Partly, and the inference is mine. Anthropic provided funding and compute, Claude judged the DPO, Claude Opus wrote the final chats, and Claude runs the 24/7 feed (`PRODUCT.md`). A sceptic can read the launch as a Claude showcase. A long write-up with seven figures is also the kind of post that gets accused of being LLM-written.
- **Do before launch:** Write the HN post and the replies yourselves, in plain prose. State the funding in the first comment, not only in the acknowledgements. Have at least one named author answer in the thread (Mercury 2's chief scientist did: "Co-founder / Chief Scientist at Inception here.", [HN](https://news.ycombinator.com/item?id=47146336)).
- **Prepared answer:** "Funding and compute came from grants, including Anthropic, and Claude was used in post-training and runs the demo feed. We say so in the write-up because it affects the model's behaviour (see the listicle note). The weights, code and modern twin are Apache 2.0; anyone can check it without us."

## Also likely to come up
1. "LLMs predict tokens; they don't think. No time-cut experiment will change that." The whole-category fight: viccis ([HN](https://news.ycombinator.com/item?id=46591972)) against strbean's reply ([HN](https://news.ycombinator.com/item?id=46592111)). Prepare one calm line and do not get drawn in.
2. "Will you release the corpus?" Asked on TimeCapsuleLLM: "Any plans to post the latest dataset?" ([Reddit](https://www.reddit.com/comments/1pkpsee/_/ntpdggr/)). `PRODUCT.md` does not say: [fill in].
3. "Can I reproduce the training? Where's the training code?" ("Created a reproducible run script", [HN](https://news.ycombinator.com/item?id=46595949)). Your repo is an inference library only.
4. "Other languages, please: French, German, the same period?" ("could you train it on datasets in other languages from the same time period?", [Reddit](https://www.reddit.com/comments/1qaawts/_/nz2b2uz/)). You list multilingual as a priority; say when.
5. "Do other cutoffs: 1900, 1875, a model per decade" (the next step in the job; TimeCapsuleLLM commenters asked for earlier cutoffs and "decade models").
6. "How does the anachronism classifier decide what is 'post-1930'?" Every mechanism you name will be asked about; this one sits at the centre of your claims.
7. "Why train your own OCR instead of using a VLM?" You answer it (VLMs hallucinate modern facts). Put that one line where people will see it.
8. "Ask it what it is / what a computer is." TimeCapsuleLLM drew "Please ask your LLM to explain its own existence." ([Reddit](https://www.reddit.com/comments/1qaawts/_/nz1owdq/)). Expect people to post the chat model's answer, and to post any line that sounds like Claude.
9. "The 'Chat' link falls over" or "what do you log from my chats?" Hosting, capacity and data handling for the chat link are "Not stated in launch material" in `PRODUCT.md`.
10. "Running Claude 24/7 to chat with a toy is burning compute for a gimmick." Inferred; waste and dystopia drew only 0.6% on comparables, so this is possible rather than likely.
11. "Your modern twin isn't a fair baseline: FineWeb is web junk, your corpus is books and newspapers." You flag the confound yourselves; expect it to be quoted back.
12. "'This summer'? It's December." `PRODUCT.md` promises a GPT-3-level model "this summer" with a citation dated April 2026. [check: the launch date, and update the roadmap wording].
13. "'Bygone' is an ordinary English word; good luck searching for it." No comparable drew a name complaint, but the name is unsearchable. [check: existing packages or models called Bygone].
14. "Is it safe to put it in front of the public unfiltered?" The flip side: a rival academic project was described as not releasing "because of "safety"" ([Reddit](https://www.reddit.com/comments/1qaawts/_/nz4pe4m/)).

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill | "Man. Been following your posts ever since you had the idea. Keep it up, such a cool project!" (206 pts, [Reddit](https://www.reddit.com/comments/1qaawts/_/nz1gr89/)); "Outstanding work" ([Reddit](https://www.reddit.com/comments/1pkpsee/_/ntnij1c/)) | Yes |
| The idea itself | "this is one of the coolest things I’ve ever seen." ([Reddit](https://www.reddit.com/comments/1pkpsee/_/ntpsxqa/)) | Yes |
| A contamination-free research instrument (the defenders' answer to objection 1) | "This kind of technique seems like a good way to test model performance against benchmarks." ([HN](https://news.ycombinator.com/item?id=46590942)) | Yes: forecasting probe, modern twin |
| It can actually chat (TimeCapsuleLLM's most-wished-for missing piece) | "Post-trained the model so it could have some amount of chat-ability" ([HN](https://news.ycombinator.com/item?id=46595949)); "it will be 100 times more fun and interesting to play with." ([Reddit](https://www.reddit.com/comments/1qaawts/_/nzbd4z5/)) | Yes: `bygone-1930-13b-chat` |
| Period voice for fiction, role-play, film | "It also has a vast potential for roleplay." ([Reddit](https://www.reddit.com/comments/1pkpsee/_/ntoul21/)); a props department could use it "for period accurae data" ([Reddit](https://www.reddit.com/comments/1qaawts/_/nz2a43f/)) | Yes |
| Bias made visible, not hidden (the defenders' answer to objection 5) | "Biases exposed through artificial constraints help to make visible the hidden/obscured/forgotten biases of state-of-the-art systems." ([HN](https://news.ycombinator.com/item?id=46593351)) | Yes |
| Released openly, unlike a rival | A rival academic team "aren't releasing it because of "safety"" ([Reddit](https://www.reddit.com/comments/1qaawts/_/nz4pe4m/)) | Yes: Apache 2.0 weights and code |
| Trained without copyrighted data | "If the output of this is even somewhat coherent, it would disprove the argument that mass amounts of copyrighted works are required to train an LLM." ([HN](https://news.ycombinator.com/item?id=46591801)) | Partly: the 1930 cutoff is the US public-domain boundary; the chat stage used Claude |
| Coding without ever seeing a computer | "I think it would be very cute to train a model exclusively in pre-information age documents, and then try to teach it what a computer is and get it to write some programs." ([HN](https://news.ycombinator.com/item?id=46593341)) | Yes (the HumanEval result); praise for the experiment, not the score |
| The same-FLOPs modern twin as a control | Inferred from your product | Yes |

## Launch route
- **How the closest comparables spread:**
  - **TimeCapsuleLLM:** the maker posted to r/LocalLLaMA first ("Training an LLM only on 1800s London texts - 90GB dataset", 559, [link](https://www.reddit.com/comments/1pkpsee)), then again a month later ("LLM trained from scratch on 1800s London texts (1.2B params, 90GB dataset)", 957, [link](https://www.reddit.com/comments/1qaawts)). The next day someone else posted it to HN as "TimeCapsuleLLM: LLM trained only on data from 1800-1875" (737 points, [link](https://news.ycombinator.com/item?id=46590280)). Two earlier HN submissions by others got 12–13 points.
  - **GuppyLM:** a maker-posted Show HN with a terse factual body, 915 points, ignited the same day ([link](https://news.ycombinator.com/item?id=47655408)).
  - **Mercury 2:** ignited by the community on HN the same day (351 points, [link](https://news.ycombinator.com/item?id=47144464)), with a co-founder answering technical questions in the thread.
  - **The "models" category overall:** ignition is HN 18 / Reddit 15 / X 7, mostly maker-ignited, median 0 days to ignite.
- **Recommended order:**
  1. **Hacker News first** (your plan, and right for this audience: the research framing and the relativity debate are HN-native). Post on a weekday morning US time, with all three authors available to answer for the first several hours.
  2. **r/LocalLLaMA the same or the next day**, but only once quantized builds exist. Without GGUF, that thread will be mostly objection 4. Lead with the numbers, as TimeCapsuleLLM did (params, tokens, cutoff, open weights).
  3. **X** for the researchers' own audience. One of you is "known for earlier widely used language models". If that person has a following, their post is your amplifier (6 of 42 model launches were ignited by a famous maker). Post a short clip of the live feed, not the write-up.
  4. Historians and humanities scholars are a separate audience that the HN thread will not reach. Send it to them directly; the data has nothing on which channel works for them.
- **Title options**, modelled on the posts that carried the comparables (plain, factual, number-led, no adjectives):
  - HN: "Bygone: an open 13B LLM trained only on English text from before 1931"
  - HN alternative: "Show HN: A 13B language model that has never read anything written after 1930"
  - r/LocalLLaMA: "13B LLM trained from scratch on 260B tokens of pre-1931 English, plus a chat version and a modern twin (Apache 2.0)"
- **First comment** (written by you, not generated):
  - who the three of you are and who funded it, including Anthropic;
  - one line each on what it is for (research instrument, conversation partner);
  - the leakage caveat with the WWII example, before anyone finds it;
  - how to run it without 28 GB (quantized link, chat link);
  - the explicit line "we have not shown it can invent anything".

I can also draft the HN post and first comment, or dig further into any single objection.

## Pre-launch checklist
- Quantized chat model (GGUF, ideally MLX) on Hugging Face, tested in llama.cpp / LM Studio / Ollama: [fill in: tested hardware].
- Chat link load-tested for HN traffic. State what it logs and keeps: [fill in].
- Live-feed policy for offensive outputs written next to the feed: [fill in].
- Leakage section with a number (probe set or estimate), how dates were assigned, and what the classifier misses.
- Base-vs-chat side-by-side outputs, so readers can see what the Claude-based post-training changed.
- Invention test cut to a short "direction, no result yet" paragraph, or a pre-registered protocol added.
- pass@1 next to pass@100. The cipher example worded as "adapts an in-context example", not "understands inverse functions".
- A three-line comparison with Ranke-4B / history-llms, TimeCapsuleLLM, Mr. Chatterbox and Machina Mirabilis, credited by name with links.
- Corpus composition table (source type, token share, country). Say whether the corpus or the training code will be released: [fill in].
- Funding (including Anthropic) stated in the first comment. Launch post and replies written by the authors.
- "This summer" roadmap wording checked against the actual launch date; citation date updated if needed.
- Name check: [check: other packages, models or products called "Bygone" on PyPI and Hugging Face].
- Credit for the "vintage language model" term: name the researcher it is borrowed from (`PRODUCT.md` mentions borrowing it but does not name them).
- Quickstart tested end to end on a clean machine: `git clone`, `uv sync`, `uv run bygone chat --model bygone-1930-13b-chat`. Confirm whether Hugging Face needs a login, and state the download size and time to first token.
