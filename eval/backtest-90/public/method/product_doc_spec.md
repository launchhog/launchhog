# Writing a fictional product brief (round 6)

You turn one real, about-to-launch product into a **fictional parallel product** with a new name and new makers, described in full detail. Pre-launch reviewers will read only your brief. They must be able to judge the product exactly as well as if they had the real one, but must not be able to tell which real product it is.

## Input (read only these)
- `src/<code>/` — material written by the makers on or before launch day: README at the launch commit, website snapshot, launch post text, Product Hunt launch intro, blog post. Files named `LIVE_site_*` were fetched today and **may contain post-launch content**: use them only for features that are consistent with the launch-time material, and drop anything that looks later (changelog entries, version numbers, user counts, testimonials, "as seen in", awards, badges, integrations not mentioned at launch).
- `src/<code>/MAKER.txt` — who the makers are, already generalised.
- `prelaunch_fields.json` entry for the code — only use: category, tags, open_source, pricing, country. Ignore every other field.
Do not use the web. Do not read anything else under this folder or elsewhere. Never look for comments, reviews, stars or reception. If the material itself mentions reception (stars, press, rankings, quotes from users), leave it out.

## Fictionalise
- New product name, new maker/company names, no real URLs, handles, domains, repo names or logos. Do not reuse distinctive taglines verbatim; paraphrase.
- Keep everything that shapes how people would react: what it does, how it works, platforms, dependencies and third-party services it builds on (keep real names of models, platforms, hardware, frameworks and well-known companies it integrates with or competes against), install steps, requirements, accounts/keys needed, pricing model and prices, licence type, privacy/data handling, performance claims and benchmarks (you may round numbers, but keep their size and how bold they are), known limitations the makers state, and the maker situation.
- Do not invent features, claims or limitations. If the material is silent on something reviewers would ask about (pricing, data handling, OS support…), write "Not stated in launch material."
- Do not add your own opinion, warnings or predictions about reception.

## Output: `briefs/<code>/PRODUCT.md`, in English, written as the makers' own internal launch doc
```
# <New name> — <one-line pitch>
## Makers
## What it is
## Who it is for
## Features (numbered, detailed: what the user sees and does, inputs/outputs, limits)
## How it works (architecture, models, dependencies, where data goes)
## Getting started (exact steps a new user goes through; requirements; accounts/keys/hardware needed; time to first result)
## Pricing and licence
## Claims and numbers we will make at launch
## Known limitations (only what the makers themselves state)
## What we have ready for launch (demo, video, website, repo, docs — as stated in the material)
```
Length: as long as the material supports (typically 800–2000 words). Precision over polish.

Also write `briefs/<code>/ALIAS.json`: `{"alias": "<new name>", "real_terms": ["<real product name>", "<real org>", "<maker names/handles>", "<domain>", ...]}` — every real identifying term you replaced, so we can check none leaked.
