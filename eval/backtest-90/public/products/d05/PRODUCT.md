# Bygone — an open 13B language model trained only on English text written before 1931

## Makers
A three-person research team publishing under the project name "Bygone": Tobias Whitcombe, Ilse Marchetti and Rowan Okafor. One member is a university machine-learning professor; another is a researcher known for earlier widely used language models. The project is funded by grants and donated compute, with no equity funding. A philanthropic grant-maker and Anthropic provided funding and compute support. The team thanks a long list of researchers for discussions. The launch write-up is signed by all three and comes with a citation entry dated April 2026.

## What it is
Bygone is a family of open-weight 13B language models plus a small Python inference library and CLI. The flagship, `bygone-1930-13b-base`, is trained only on pre-1931 English-language text. We call this kind of model a "vintage" language model, a term borrowed from another AI researcher. We release three models:

- `bygone-1930-13b-base`: base model trained on 260B tokens of historical English text dated before 31 December 1930.
- `bygone-1930-13b-chat`: an instruction-tuned version, made into a conversation partner without modern chat transcripts or off-the-shelf instruction data (see How it works).
- `bygone-web-13b-base`: a "modern twin" with the same architecture and the same training FLOPs, trained on FineWeb. It exists for controlled comparisons between vintage and modern models. The material warns that temporal coverage is not the only difference between the two corpora. For example, the mix of subject matter differs a lot, so the team says it must be careful about claims that contrast the two models.

We present it as both a fascinating conversation partner (a simulated "talk to someone from the past" experience) and a research tool for studying AI in general: forecasting, generalization without contamination, and how much model behaviour comes from the web as a data source. We say it is the largest vintage language model we know of, and we name other vintage LM projects working alongside it: Ranke-4B, Mr. Chatterbox and Machina Mirabilis.

## Who it is for
- AI researchers studying generalization, forecasting, contamination, data diversity, and model personas and dispositions.
- Humanities academics and historians.
- Institutions holding historical texts (we offer to help make them accessible, including with our OCR model).
- Artists and writers who want to experiment with an "old-time" voice.
- Funders or compute donors interested in supporting vintage LM development.
- Anyone curious to "talk to someone from 1930".

## Features
1. **Three downloadable 13B checkpoints** (base vintage, chat vintage, modern-twin base), hosted on Hugging Face and fetched automatically on first use.
2. **Python API.** `Bygone("<model-name>")` loads a model. `.generate(prompt, temperature=..., max_tokens=...)` returns a result object with `.text`. `.stream(prompt)` yields tokens as they are produced.
3. **Chat API for the instruction-tuned model.** `Message(role=..., content=...)` objects; `.chat(messages, temperature=...)` handles multi-turn conversation and `.chat_stream(messages)` streams the reply. Single-turn prompts also work through `.generate`. Example prompts in the docs: an essay predicting life in 1960, and the causes of the French Revolution followed by a follow-up question.
4. **Pre-download helper.** `download_model("<name>")` for setup scripts.
5. **CLI** (run through `uv run bygone ...`): `generate "<prompt>" --model <name> -t <temp>`, interactive `chat --model <name>`, `download <name>`, `download all`, and `list` to show the available models.
6. **Live demo feed on the launch page:** a 24/7 live feed of Claude Sonnet 4.6 prompting `bygone-1930-13b-chat` to explore its knowledge, capabilities and leanings. A note says the outputs reflect the culture and values of the training texts, not the authors' views. There is also a "Chat" link on the page.
7. **Research results in the launch write-up** (see Claims).

## How it works
- **Data.** Hundreds of billions of pre-1931 English tokens, gathered with help from the work of the Institutional Data Initiative, the Internet Archive and Common Pile. Sources: books, newspapers, periodicals, scientific journals, patents and case law. The cutoff is the end of 1930 because that is the US public-domain boundary. The corpus is mainly English because checking the pipeline needs deep knowledge of the source documents and the team are native English speakers. Multilingual expansion is a high priority.
- **Leakage filtering.** A document-level n-gram anachronism classifier filters the pretraining corpus. It is not perfect (see Known limitations).
- **OCR.** All text was transcribed from physical sources. Classic OCR struggles with complex layouts. Modern VLM-based OCR is more accurate but tends to hallucinate modern facts into the corpus, so we did not want it. We are building our own "vintage OCR" system to re-transcribe the corpus.
- **Post-training, built from scratch** to avoid baking in modern knowledge, style and assistant expectations:
  1. We generated instruction-response pairs from historical reference texts with regular structure (etiquette manuals, letter-writing manuals, cookbooks, dictionaries, encyclopedias, poetry and fable collections; examples run from 1859 to 1914) and ran SFT with a simple chat format.
  2. We ran online DPO on rollouts from synthetic prompts (summarization, direct information requests, coherent multi-turn continuation), with Claude Sonnet 4.6 as the judge.
  3. A final SFT round on rejection-sampled multi-turn synthetic chats between Claude Opus 4.6 and the model, to smooth out rough edges in conversation.
- **Inference.** Local, in bfloat16 on a CUDA GPU, using PyTorch. Weights come from Hugging Face. The material says nothing about a hosted API or about what happens to data in the live demo or the chat link: Not stated in launch material.

## Getting started
Requirements: Python ≥ 3.11, PyTorch ≥ 2.1, a CUDA GPU with ≥ 28 GB VRAM (bfloat16 inference), and about 26–50 GB of disk per model. You need no account or key beyond downloading from Hugging Face (any Hugging Face login requirement is not stated).

Steps:
1. `git clone` the repo, `cd` into it, and run `uv sync`.
2. Optionally pre-download: `uv run bygone download bygone-1930-13b-base` (or `download all`).
3. Run `uv run bygone chat --model bygone-1930-13b-chat`, or use the Python API as above.

Time to first result: Not stated in launch material. The first run includes downloading a model of tens of GB.

## Pricing and licence
Free. Code and weights are open under Apache 2.0. No paid tier.

## Claims and numbers we will make at launch
- 13B parameters, 260B training tokens, knowledge cutoff 31 December 1930. "The largest vintage language model we are aware of."
- **Forecasting probe:** about 5,000 historical event descriptions from the New York Times "On This Day" feature, scored for surprisingness (bits per byte) and grouped by decade. Surprise rises after the cutoff, most sharply in the 1950s–60s, then levels off. Inspired by Calcifer Computing's work on Temporal Language Models.
- **Invention test idea:** can a vintage model arrive at later inventions or discoveries, such as the helicopter patent (1935), Turing machines (1936) or xerography (1942)? This is framed with a well-known AI lab leader's question about whether a model trained up to 1911 could rediscover General Relativity. It is presented as a direction, not a result.
- **Coding without ever seeing a computer:** HumanEval pass@100 with few-shot Python examples, run on vintage/modern pairs at several sizes. Vintage models are far behind web-trained models but improve slowly and steadily with scale. Every correct vintage solution is a simple one-liner or a small edit of an in-context example. The showcase example is writing a rotation-cipher decoder from the encoder by swapping an addition for a subtraction, which we read as a sign of understanding inverse functions.
- **Benchmarks against the modern twin** (same FLOPs): on average the vintage model does worse on standard LM evals, even after correcting for anachronism. Removing questions that are anachronistic for 1930 cuts the gap roughly in half. Performance is similar on core language understanding and numeracy.
- **OCR experiment:** with conventional OCR text, an LM reaches only 30% of the learning efficiency of one trained on human transcriptions of the same texts. Regex cleaning raises this to 70%.
- **Post-training:** the judge's average instruction-following score on a held-out set rose from 2.0 to 3.4 (out of 5).
- **Roadmap:** a GPT-3-level vintage model, which we hope to release "this summer". A preliminary estimate says the corpus could grow to well over a trillion tokens, which would be enough for a GPT-3.5 / original-ChatGPT-level model. Further plans: grow and multilingualize the corpus, re-OCR it, improve leakage detection, and refine post-training with historians, including methods for accurate historical personas. Longer term, we want vintage base models to act as judges so the post-training pipeline can be fully era-appropriate.

## Known limitations
- Temporal leakage. An earlier 7B version clearly knew about the Roosevelt presidency and New Deal legislation. The 13B model also knows some details of World War II and the immediate post-war order (the United Nations, the division of Germany). A sample answer about the 1936 US president shows this.
- It underperforms the modern twin on standard and knowledge evaluations. We suspect poor OCR quality and differences in subject-matter mix.
- Comparisons with the modern twin are confounded by differences in subject matter, not only in era.
- Coding ability is minimal: only trivial one-liners or small edits work.
- Post-training with AI feedback (from Claude) inevitably shapes behaviour in anachronistic ways. The 7B version came out of RL "speaking in listicles".
- The corpus is mainly English only.
- It reflects the culture and values of its sources and can produce offensive outputs.
- It needs a GPU with ≥ 28 GB of VRAM.

## What we have ready for launch
- A GitHub repo with an inference library, a README, a Python API and CLI examples, under Apache 2.0.
- Three model checkpoints on Hugging Face.
- A long launch write-up on the project website with seven figures (forecasting, invention examples, HumanEval, benchmarks vs. modern twin, leakage example, OCR experiment, post-training sources).
- An embedded 24/7 live feed of Claude chatting with the model, plus a chat link.
- A collaboration call-out for researchers, data holders, funders, humanities scholars and artists.
- A Hacker News launch post.
