# Launch review: Bygone (open 13B model trained only on pre-1931 English text)

## In one paragraph
Bygone is three open-weight 13B checkpoints (a pre-1931 base model, a pre-1931 chat model, and a FineWeb "modern twin"), plus a small Python library and CLI. It is pitched both as a "talk to someone from 1930" toy and as a research tool for forecasting, contamination-free generalization and data studies. It is free under Apache 2.0, and you plan to launch with a Hacker News post. The closest comparable in the data, TimeCapsuleLLM (a solo student's 1800–1875 London model), reached 957 upvotes on r/LocalLLaMA and 737 points on HN. That shows the idea itself is a crowd-pleaser, so expect warm goodwill at the top of the thread. **Expect an HN thread that is curious but argumentative, not hostile.** The harsh part comes from people who take your own claims literally. First: your model is not actually sealed at 1930. Your own launch material admits it knows about WWII and the UN. Second: the chat model was shaped by Claude at every post-training step, and the live demo is Claude doing the talking, so critics will say the "1930 voice" is partly a 2026 voice. Third: the "could it rediscover relativity?" framing will pull half the thread into a long argument about whether LLMs can think at all. That argument drew 29 direct replies on the comparable's HN thread. Fourth: almost nobody reading can run it, because it needs a CUDA GPU with at least 28 GB of VRAM and has no quantized build. All four critiques are largely correct. Three of them can be fixed or defused before launch.

## What I read
- **Your project:** `PRODUCT.md`, the only file in the project folder. There is no code, README, landing page or repo to check. Every statement about the product below comes from that doc. Where the doc is silent, I mark it `[fill in: …]` or `[check: …]`.
- **Comparable breakouts:**
  - **TimeCapsuleLLM**: the same idea at small scale. A period-only corpus, trained from scratch, open, solo maker. It is by far the closest comparable, with 515 comments.
  - **GuppyLM**: a tiny from-scratch LM with a persona, launched as a Show HN (915 points). It shows how HN treats "fun research toy" models.
  - **nanochat**: training a chat model from scratch. Few usable comments.
  - **Bonsai (PrismML)**: an open-weight model launch on HN and r/LocalLLaMA with headline claims, scrutinised by benchmarks and "will it run" questions.
  - **Mercury 2**: a model launch carried on HN, with a research claim and a chief scientist answering in the thread.
- **How much I read:** the checklist scanned 1,018 HN and Reddit replies across these five. I read about 200 closely, mostly TimeCapsuleLLM's HN and Reddit threads. I also ran a grep across all 55k comments for leakage, contamination, "vintage" and cutoff themes.
- **Data limits that matter here:**
  - Only one true comparable (TimeCapsuleLLM). Most quotes below come from its threads, so several objections rest on one close comparable plus a clear exposure in your doc, not on many products.
  - TimeCapsuleLLM was a tiny (300M–1.2B) base model with no chat tuning. Some of its criticism ("gibberish", "base model can't answer") will not transfer to you, while new criticism about your chat tuning will.
  - Every product in the data succeeded. I cannot show what sank similar launches.
  - Nanochat and Bonsai case files have no teardown, so their launch routes are partial.

## The product itself
- **Who it is for, and what they do today:**
  - *Curious readers, writers and roleplayers* today prompt a modern chat model to "talk like it's 1930". That is the do-nothing alternative.
  - *AI researchers* studying contamination or forecasting today use date-cutoff checkpoints of web models, or small period models like TimeCapsuleLLM and history-llms.
  - *Historians* today read the sources.
- **Is the need real? Strong as curiosity and research interest; Weak as a tool people would use every day.**
  - In the roughly 60 TimeCapsuleLLM comments I classified on this point, about 10 describe wanting to use or build this, against about 4 asking what it proves or calling it pointless.
  - For: "I had this idea that it would be fun to probe the model with ideas and see what it thought" ([Reddit](https://www.reddit.com/comments/1qaawts/_/nz1lrn5/), 97 pts). And "even a props department would be able to use it for period accurae data" ([Reddit](https://www.reddit.com/comments/1qaawts/_/nz2a43f/)).
  - Against: "It will be 99% wrong and then someone will say 'oh but look at this tea leaf over here!" ([HN](https://news.ycombinator.com/item?id=46594539)).
  - Note that the defenders' case is about the experiment, not about daily use.
- **Already out there:**
  - **TimeCapsuleLLM** (in the data). You are far ahead on scale (13B vs ≤1.2B), chat tuning, leakage filtering and a controlled twin. It is ahead on one thing: purity of the story (no frontier model in its pipeline).
  - **history-llms (github.com/DGoettlich/history-llms)**, cited on HN as "Done few weeks ago" ([HN](https://news.ycombinator.com/item?id=46590979)). `[check: whether this is the Ranke-4B project your doc names]`.
  - **Mr. Chatterbox and Machina Mirabilis**: named in your doc, not in the data.
  - **Prompting a modern model to role-play 1930** (from general knowledge, not in the data). It is ahead on fluency, availability and running on any laptop. It is behind on authenticity: it knows the future.
- **What got comparables picked up:**
  - A one-line, concrete hook with the period in the title ("LLM trained only on data from 1800-1875"). You: **have**.
  - Sample outputs people could laugh at or quote. You: **partly**. The live feed exists, but it shows Claude's prompts, not a reader's own prompt.
  - A one-click way to try it. On TimeCapsuleLLM, simonw's top question was for "a low-friction way to run prompts". You: **partly**. There is a chat link, but no GGUF/MLX build and nothing runs under 28 GB.
  - The maker answering in the thread. You: `[fill in: who will be in the HN thread on launch day]`.
- **What would stop a willing user:**
  - A CUDA GPU with ≥ 28 GB VRAM, bf16 only. That excludes 24 GB consumer cards and every Mac (from general knowledge, not in the data).
  - 26–50 GB download per model.
  - Undefined Hugging Face login requirement.
  - An undefined data policy for the chat link.

| Gap, biggest first | Evidence | Cost | Fix (rough size) |
|---|---|---|---|
| ★ No way to run it below 28 GB VRAM; no GGUF/MLX/quantized build; Mac and AMD excluded | `PRODUCT.md` Getting started ("CUDA GPU with ≥ 28 GB VRAM (bfloat16 inference)"). TimeCapsuleLLM drew "Ye olde GGUF hhhuuuuuuwhen" and simonw's ask for Ollama/llama.cpp/LM Studio builds. Bonsai's thread was dominated by "will it run" (objection 4) | Blocks adoption | Publish 8-bit and 4-bit GGUF plus an MLX build of the chat model, with the VRAM need of each in the README (medium) |
| ★ The "era-pure" chat model is shaped by Claude at every post-training step, and nothing measures how much 2026 leaked in that way | `PRODUCT.md` How it works: Claude Sonnet 4.6 as DPO judge, final SFT on chats with Claude Opus 4.6. Known limitations admit it. TimeCapsuleLLM HN: fine-tuning data "would obviously contaminate the model with 2026 knowledge" (objection 2) | Hurts (credibility of the main claim) | Publish an anachronism rate for base vs chat on the same probe set; ship a base-model few-shot chat template as a Claude-free option; release the synthetic post-training data (medium) |
| ★ Leakage is admitted but not quantified; corpus, filter and document list are not released | `PRODUCT.md` Known limitations (WWII, UN, division of Germany). TimeCapsuleLLM: "It'd be difficult to prove that you hadn't leaked information" and the request to release the "full, actual dataset" (objections 1, 8) | Hurts | Publish the anachronism classifier, a leakage probe set with scores, and the corpus document IDs with dates. Say plainly what can and cannot be released (medium) |
| The live demo is Claude prompting the model; readers cannot easily try their own prompt, and the chat link's logging and limits are unstated | `PRODUCT.md` Features 6; "Not stated in launch material" on demo data. TimeCapsuleLLM wish: "Released a web demo so that we could try it out" | Hurts | Make the chat link the hero; state rate limits and what is logged; pre-load 5 strong reader prompts (small) |
| The headline research claims invite "your own numbers hurt you" | `PRODUCT.md` Claims: vintage worse than twin; HumanEval wins are one-liners; instruction score 3.4/5 judged by Claude (objection 6) | Cosmetic to hurts | Lead with the forecasting probe; label invention and coding as exploratory; report variance or confidence intervals where you have them (small) |

This is how people are likely to see the need and the product, read from products that all succeeded. It is not a forecast of success.

## Likely objections, most likely first
How to weigh this list: in backtests against real launches, about two in three of the first five showed up in the real thread, and about one in three of the rest did.

### 1. "It's not actually a 1930 model. Your own example shows it knows about WWII and the UN. Reprints, footnotes and misdated scans leak the future."
- **How likely:** Very likely. TimeCapsuleLLM drew it on both Reddit and HN, and you are clearly exposed: you publish the leak yourself.
- **Seen on comparables:** 1 close comparable, on two platforms.
  - TimeCapsuleLLM: "It'd be difficult to prove that you hadn't leaked information to the model." ([HN](https://news.ycombinator.com/item?id=46591578))
  - TimeCapsuleLLM: "Did you omit post-1800 works that reprinted older texts" ([Reddit](https://www.reddit.com/comments/1pkpsee/_/ntmud93/), 51 pts)
- **Does it apply to you?** Yes. `PRODUCT.md` Known limitations: the 7B "clearly knew about the Roosevelt presidency and New Deal legislation". The 13B knows details of WWII, the UN and the division of Germany, and the filter "is not perfect". The pitch ("trained only on pre-1931 English text") is stronger than the result.
- **Do before launch:**
  - Change the one-liner from "trained only on text written before 1931" to "trained on text dated before 1931, with leakage filtering; some later knowledge still gets through".
  - Publish a leakage number: the share of a fixed probe set of post-1930 facts the model answers correctly, for base and chat.
  - Explain the main leak routes you found: publication date vs. composition date, later editions, and catalogue metadata `[fill in: which routes you actually identified]`.
- **Prepared answer:** "Yes, it leaks, and we show it on the launch page. The 13B knows some WWII and post-war facts. The filter is a document-level n-gram anachronism classifier, and on our probe set it lets through `[fill in: %]`. We think the main sources are `[fill in]`. We'd rather publish the leak than claim a clean 1930 cutoff."

### 2. "The chat model was trained by Claude. Claude judged it and Claude wrote its final chats. It's Claude in a top hat, and the 24/7 demo is literally Claude talking to it."
- **How likely:** Very likely. One close comparable drew the general version ("fine-tuning will contaminate it"), and your exposure is unusually high and visible.
- **Seen on comparables:** 1 close comparable.
  - TimeCapsuleLLM: "any of the available fine tuning datasets would obviously contaminate the model with 2026 knowledge." ([HN](https://news.ycombinator.com/item?id=46593032))
  - TimeCapsuleLLM: "contaminate the model with your own knowledge of relativity, leading it on to \"discover\" what you know" ([HN](https://news.ycombinator.com/item?id=46601184))
- **Does it apply to you?** Yes.
  - `PRODUCT.md` How it works: SFT, then online DPO with Claude Sonnet 4.6 as judge, then a final SFT on rejection-sampled chats with Claude Opus 4.6.
  - Known limitations: "Post-training with AI feedback (from Claude) inevitably shapes behaviour in anachronistic ways".
  - Feature 6: the live feed is Claude Sonnet 4.6 prompting the model.
  - Add the Anthropic funding in the Makers section, and some readers will also read it as an Anthropic showcase (my inference).
- **Do before launch:**
  - Ship and document a Claude-free path: the base model with a few-shot chat prompt built only from period texts, side by side with the chat model.
  - Report an anachronism rate for base vs. chat.
  - Show at least one feed or demo where a human's prompts, not Claude's, are visible.
  - State the Anthropic support in the first comment, not just the acknowledgements.
- **Prepared answer:** "Fair. The pretraining data is pre-1931. The chat behaviour is not era-pure, because the DPO judge and the final SFT chats came from Claude, and we say so in the limitations. The SFT data comes from period manuals and reference texts (1859–1914 examples). If you want the purest 1930 signal, use `bygone-1930-13b-base` with the few-shot template `[fill in: path]`. Long term we want vintage base models as the judges. Anthropic provided funding and compute `[fill in: whether they had any say in the research]`."

### 3. "Could it rediscover relativity / the helicopter? No. LLMs only predict tokens. And if you prompt it toward the answer, you've just leaked the answer. This is reading tea leaves."
- **How likely:** Very likely. On TimeCapsuleLLM this *was* the head of the HN thread: the top-engaged comment had 29 replies, and the next two had 9 each. GuppyLM's thread also drifted into philosophy ("Nagel's point was quite literally the opposite"). Your doc explicitly invites it by citing a lab leader's General Relativity question.
- **Seen on comparables:** 2 comparables.
  - TimeCapsuleLLM: "It will be 99% wrong and then someone will say 'oh but look at this tea leaf over here! It's almost correct\"'" ([HN](https://news.ycombinator.com/item?id=46594539))
  - TimeCapsuleLLM: "That's how p-hacking works (or doesn't work). This is analogous to shooting an arrow and then drawing a target around where it lands." ([HN](https://news.ycombinator.com/item?id=46598325))
- **Does it apply to you?** Yes. `PRODUCT.md` Claims, "Invention test idea": helicopter patent (1935), Turing machines (1936), xerography (1942), "framed with a well-known AI lab leader's question…", "presented as a direction, not a result". The "coding without ever seeing a computer" rotation-cipher example will draw the same "drawing the target afterwards" critique.
- **Do before launch:**
  - Move the invention test to a short "future work" section, out of the headline figures.
  - If you keep it, pre-register the protocol: who writes the prompts, blind to what, and what counts as a hit.
  - Do not use the GR question in the HN title or first comment.
  - Prepare one neutral line for the "can LLMs think" drift and do not get pulled into it.
- **Prepared answer:** "Agreed that an un-blinded prompt can smuggle in the answer, which is why we did not report the invention test as a result. The result we stand behind is the forecasting probe: surprise on about 5,000 NYT 'On This Day' events rises after 1930. If people want to design a blinded invention protocol with us, we're interested."

### 4. "Cool, but I can't run it. 28 GB of VRAM in bf16? GGUF when? MLX? Is there a hosted API?"
- **How likely:** Very likely. Three of the five comparables drew run-it-myself questions, and your hardware bar is higher than any of them.
- **Seen on comparables:** 3 comparables.
  - TimeCapsuleLLM: "Anyone seen a low-friction way to run prompts through this yet, either via a hosted API or chat UI or a convenient GGML or MLX build that runs in Ollama or llama.cpp or LM Studio?" ([HN](https://news.ycombinator.com/item?id=46590569), simonw, 4 replies)
  - TimeCapsuleLLM: "Ye olde GGUF hhhuuuuuuwhen my good sir?" ([Reddit](https://www.reddit.com/comments/1qaawts/_/nz3g81c/))
  - Bonsai: "Really want to see t/s stats of llama.cpp with these models locally." ([Reddit](https://www.reddit.com/comments/1smb3wd/_/ogcyimf/), 52 pts)
- **Does it apply to you?** Yes.
  - `PRODUCT.md` Getting started: Python ≥ 3.11, PyTorch ≥ 2.1, CUDA GPU ≥ 28 GB VRAM, 26–50 GB disk per model. Inference is "bfloat16 on a CUDA GPU". No quantized format, no Apple Silicon, no hosted API.
  - A 13B in bf16 does not fit on the 24 GB cards most r/LocalLLaMA readers own (general knowledge).
- **Do before launch:**
  - Upload GGUF (Q8_0, Q4_K_M) and MLX versions of `bygone-1930-13b-chat` and test each on a clean machine.
  - Add a "which file for my hardware" table to the README.
  - Make the chat link prominent, and state its rate limits.
  - Say whether a Hugging Face login is needed `[fill in]`.
- **Prepared answer:** "The reference library runs bf16 on CUDA (≥ 28 GB). Quantized builds are at `[fill in: links]`. `[fill in: Q4]` runs in about `[fill in]` GB. If you just want to talk to it, the chat link is `[fill in]`, and here is what we log: `[fill in]`."

### 5. "This has been done. TimeCapsuleLLM, history-llms, Ranke… How is this different, and why not just ask Claude to role-play 1930?"
- **How likely:** Likely. Two comparables drew "how does this compare" on HN, and your space now has several named peers.
- **Seen on comparables:** 2 comparables.
  - TimeCapsuleLLM: "Done few weeks ago: https://github.com/DGoettlich/history-llms" ([HN](https://news.ycombinator.com/item?id=46590979))
  - GuppyLM: "How does this compare to Andrej Karpathy's microgpt … or minGPT" ([HN](https://news.ycombinator.com/item?id=47658988))
- **Does it apply to you?** Partly. `PRODUCT.md` names Ranke-4B, Mr. Chatterbox and Machina Mirabilis and claims "the largest vintage language model we are aware of". That is a real difference (13B, chat-tuned, modern twin), but only if the page says so in one table. The role-play alternative is from general knowledge, not in the data.
- **Do before launch:**
  - Put a 4-row comparison table near the top: corpus cutoff, size, chat or base, twin or control, open data.
  - Include one side-by-side: the same question to Bygone-chat and to a modern model told to "answer as a 1930 writer", showing where the modern model leaks the future.
- **Prepared answer:** "Ranke-4B, TimeCapsuleLLM, Mr. Chatterbox and Machina Mirabilis are doing related work, and we link them. What's new here: 13B on 260B tokens, a chat model built without modern instruction data, and a same-FLOPs FineWeb twin for controlled comparisons. A modern model role-playing 1930 still knows 1931 onwards. That's the thing we're trying to remove."

### 6. "Your own charts undercut you. It's worse than the twin, the 'coding' is one-liners copied from the prompt, and the 3.4/5 instruction score was graded by Claude."
- **How likely:** Likely. Claim doubt hit 3 of 5 comparables (Bonsai 8.7%, Mercury 7.5%, TimeCapsuleLLM 5.2% of comments), and your write-up has seven figures for HN to dissect.
- **Seen on comparables:**
  - Bonsai: "bonsai vs qwen3.5 based on my benchmark" ([Reddit](https://www.reddit.com/comments/1s9zumi/_/odse3hv/), 283 pts)
  - GuppyLM: "I like the idea, just that the examples are reproduced from the training data set." ([HN](https://news.ycombinator.com/item?id=47657381))
- **Does it apply to you?** Yes. `PRODUCT.md` Claims:
  - The vintage model is worse on average than the twin.
  - Every correct HumanEval solution is "a simple one-liner or a small edit of an in-context example".
  - The rotation-cipher example is read as "a sign of understanding inverse functions".
  - The instruction-following score of 2.0 → 3.4 is judged by Claude.
- **Do before launch:**
  - Drop or soften "understanding inverse functions".
  - Give the HumanEval absolute numbers with the in-context examples shown.
  - Report the instruction score with a second judge or a human spot-check `[fill in: whether you have one]`.
  - Lead with the forecasting probe and the "anachronism-filtered evals halve the gap" result.
- **Prepared answer:** "Correct, the vintage model is weaker, and we say so. Removing 1930-anachronistic questions closes roughly half the gap, and core language and numeracy are similar. The coding result is a curiosity about trend with scale, not a capability claim."

### 7. "How racist is it? A model trained only on 1920s newspapers will happily produce period views on race, women and colonies."
- **How likely:** Likely. TimeCapsuleLLM drew this on both HN and Reddit, and your chat model makes it much easier to elicit.
- **Seen on comparables:** 1 close comparable, two platforms.
  - TimeCapsuleLLM: "Morbidly curious, has it learned racial biases?" ([Reddit](https://www.reddit.com/comments/1qaawts/_/nz2s8x1/))
  - TimeCapsuleLLM: "~reduce modern bias~ enhance past bias" ([HN](https://news.ycombinator.com/item?id=46592754))
- **Does it apply to you?** Yes. `PRODUCT.md` Known limitations: "It reflects the culture and values of its sources and can produce offensive outputs". The live feed carries a disclaimer. Whether the chat link does is not stated.
- **Do before launch:**
  - Put the same note on the chat link.
  - Decide whether the chat link filters anything, and say so.
  - Expect someone to post an ugly screenshot from the 24/7 feed. Review what it has produced in the last weeks.
- **Prepared answer:** "Yes, it reflects 1920s attitudes, which is part of what makes it useful for historians and for studying where model values come from. Here's our note on that `[fill in: link]`, and here's what the public chat does and doesn't filter `[fill in]`."

### 8. "Release the dataset and the training code, or it's not reproducible."
- **How likely:** Possible. One comparable drew it on HN and Reddit, and your doc does not say what data or training code ships.
- **Seen on comparables:**
  - TimeCapsuleLLM: "Released the full, actual dataset (untokenized, why did you pretokenize the small dataset release?)" ([HN](https://news.ycombinator.com/item?id=46595949))
  - TimeCapsuleLLM: "Any plans to post the latest dataset? Sounds useful to have on hugging face." ([Reddit](https://www.reddit.com/comments/1pkpsee/_/ntpdggr/))
- **Does it apply to you?** Partly. `PRODUCT.md` lists inference code and weights under Apache 2.0, but says nothing about releasing the corpus, the anachronism classifier, the post-training data or the training code.
- **Do before launch:** State what is released, what is not, and why (licensing of sources from IDI, Internet Archive and Common Pile) `[fill in]`.
- **Prepared answer:** "Weights and inference code are Apache 2.0. The corpus `[fill in: released / document IDs only / not yet, because…]`. The anachronism classifier and post-training data `[fill in]`."

## Also likely to come up
1. "So who is this *for*? It's a fun toy for an afternoon. What would a historian actually do with it that the archive doesn't?" Premise. TimeCapsuleLLM's defenders answered with roleplay and props-department uses; your doc lists six audiences but no concrete task.
2. "How did you do the OCR, and why not a VLM? Your own experiment says bad OCR costs 70% of learning efficiency, so isn't the model mostly learning scan noise?" How it works. "How did you go about assembling the training data?" was asked on TimeCapsuleLLM ([Reddit](https://www.reddit.com/comments/1qaawts/_/nz1wrmm/), 20 pts).
3. "Why stop at 1930? Because of US copyright? So this is a copyright-law cutoff, not a scientific one." Why this component. Your doc says the cutoff is the US public-domain boundary.
4. "Is this proof you don't need copyrighted data to train an LLM?" A thread-drift line. "it would disprove the argument that mass amounts of copyrighted works are required" ([HN](https://news.ycombinator.com/item?id=46591801)). Prepare one neutral sentence.
5. "Mostly English, mostly American? Give me 1900s German science texts / French / other languages." A wish, raised on TimeCapsuleLLM ("could you train it on datasets in other languages") and by an HN commenter training on German texts to 1904. Your corpus is "mainly English".
6. Wishes, named exactly: GGUF plus an Ollama/LM Studio entry; a release of the raw corpus on Hugging Face; a 1900- or 1875-cutoff variant ("the same thing for another year").
7. "Use it as a contamination-free benchmark harness: how does the architecture do on held-out post-cutoff tasks?" Researchers see this as the real use ([HN](https://news.ycombinator.com/item?id=46590942)). Have one sentence on the forecasting probe ready.
8. "I asked it who was president in 1936 and it knew." Expect day-one screenshots. Your own limitations section already shows this example, so link it before someone "discovers" it.
9. "The chat link is down / rate-limited." Day-one breakage. Load-test the chat endpoint `[fill in: expected capacity]`.
10. "Funded by Anthropic, judged by Claude, demoed by Claude: is this an Anthropic ad?" Who is behind it. Not seen on comparables (the who_is_behind bucket is under 1%), but your exposure is unusual. Disclose it in the first comment.
11. "'Vintage language model', who coined that?" The name and the post. Your doc says the term is "borrowed from another AI researcher"; credit them by name on the page. `[check: whether "Bygone" collides with an existing app, model or package name]`.
12. "Why compare against a FineWeb twin and not a real web model at the same size, like Llama/OLMo 13B?" Your baseline. Your doc concedes the twin differs in subject mix, so expect "then the comparison tells us little".

## What people will praise — from comparables and from your product
| Praised for | Evidence | You |
|---|---|---|
| Plain goodwill and admiration for the effort | TimeCapsuleLLM: "Man. Been following your posts ever since you had the idea. Keep it up, such a cool project!" ([Reddit](https://www.reddit.com/comments/1qaawts/_/nz1gr89/), 206 pts, the top reply) | Yes |
| The idea itself | TimeCapsuleLLM: "this is one of the coolest things I’ve ever seen." ([Reddit](https://www.reddit.com/comments/1pkpsee/_/ntpsxqa/)) | Yes |
| Training from scratch on a curated corpus (the craft) | TimeCapsuleLLM: "There needs to be a lot more people who work on their LLM craft in this way" ([Reddit](https://www.reddit.com/comments/1pkpsee/_/ntnij1c/), 61 pts) | Yes |
| A personal use: fiction, roleplay, period research | TimeCapsuleLLM: "It also has a vast potential for roleplay." ([Reddit](https://www.reddit.com/comments/1pkpsee/_/ntoul21/)) | Yes |
| A research tool for contamination-free testing and forecasting | TimeCapsuleLLM: "seems like a good way to test model performance against benchmarks" ([HN](https://news.ycombinator.com/item?id=46590942)) | Yes |
| Defenders' answer to the premise objection: "it's a cool project, not a product" | GuppyLM: "Who cares how it compares, it's not a product it's a cool project" ([HN](https://news.ycombinator.com/item?id=47660479)) | Yes |
| Free and open weights | Inferred from your product (Apache 2.0, three checkpoints). Open release was a precondition of every comparable's praise | Yes |
| A chat model that answers, unlike the earlier base-only period models | Inferred from your product. TimeCapsuleLLM's top technical reply was that it was "a base model, not an instruct model" ([Reddit](https://www.reddit.com/comments/1qaawts/_/nz1ullr/), 99 pts) | Yes |
| Scale and the controlled twin: finally big enough to be a real experiment | Inferred from your product. TimeCapsuleLLM was dismissed as "I would not call this LLM. This is not large." ([HN](https://news.ycombinator.com/item?id=46598671)) | Yes |
| Candour about the limits (leakage shown openly) | Not praised on comparables; listed only as a possible bonus if you answer in-thread | Partly |

## Launch route
- **How the closest comparables spread:**
  - **TimeCapsuleLLM.** The maker posted to r/LocalLLaMA first: "Training an LLM only on 1800s London texts - 90GB dataset" ([559 upvotes](https://www.reddit.com/comments/1pkpsee), 12 Dec 2025). Early HN submissions by others got only 13 and 12 points. A month later the maker posted again, "LLM trained from scratch on 1800s London texts (1.2B params, 90GB dataset)" ([957 upvotes](https://www.reddit.com/comments/1qaawts), 11 Jan 2026). The next day a third party posted "TimeCapsuleLLM: LLM trained only on data from 1800-1875" on HN ([737 points](https://news.ycombinator.com/item?id=46590280)).
  - **GuppyLM.** A maker Show HN that ignited on day 0 ([915 points](https://news.ycombinator.com/item?id=47655408)) with a short body: parameter count, data size, lines of code, training time.
  - **Mercury 2.** Community-submitted to HN (351 points), with the chief scientist answering technical questions in the thread.
- **Recommended order:**
  - HN is the right primary, as you planned. Two of the three comparables with route data caught fire there, and your write-up is the kind HN reads.
  - Post to r/LocalLLaMA the same or next day, **only once the GGUF build exists**. Without it, that sub's first reply will be "when GGUF" (objection 4).
  - If one of your team already has a following on X (your doc mentions a researcher known for earlier widely used models), a thread from them with 3–4 striking transcripts can run in parallel `[fill in: whether they will post]`.
  - Post once per community.
- **Title options**, modelled on TimeCapsuleLLM's HN title (a plain fact, the period in the title):
  - "Bygone: a 13B LLM trained only on text from before 1931"
  - "Show HN: Bygone – open 13B model trained on pre-1931 English, with a modern twin for comparison"
  - Avoid "rediscover relativity" and "vintage" in the title.
- **First comment:** who you are, including that Anthropic provided funding and compute. Then:
  - the hardware bar and links to the quantized builds;
  - that the chat model was post-trained with Claude as judge, and how to get a Claude-free signal from the base model;
  - the known leakage, with the numbers;
  - what is and is not released.

  Write it yourselves; TimeCapsuleLLM threads drew "Thanks, ChatGPT" ([Reddit](https://www.reddit.com/comments/1pkpsee/_/ntolc5c/)).

Happy to draft the HN post and first comment, or go deeper on any objection.

## Pre-launch checklist
1. ★ GGUF (Q8, Q4) and MLX builds of the chat model, each tested end to end on a clean machine, with a "which file for my hardware" table.
2. ★ A Claude-free path (base model + period few-shot chat template) and a published anachronism rate for base vs. chat.
3. ★ A leakage probe set with numbers; publish the classifier and corpus document IDs, or say why not.
4. Rewrite the one-liner so it does not promise a clean 1930 cutoff.
5. Move the invention test to "future work"; drop the GR framing from the title and first comment.
6. Soften "understanding inverse functions"; show the HumanEval in-context examples next to the wins.
7. Add the offensive-output note to the chat link; state rate limits and what the chat link logs.
8. A 4-row comparison table vs. TimeCapsuleLLM, Ranke-4B, Mr. Chatterbox and Machina Mirabilis, and credit the researcher who coined "vintage language model".
9. Disclose Anthropic funding and compute in the first comment.
10. Test that `git clone` → `uv sync` → `uv run bygone chat` works on a fresh machine; check whether Hugging Face needs a login; check that every link in the write-up resolves.
11. `[check: name collisions for "Bygone"]`.
12. Write the post and the in-thread replies yourselves; post once per community.
