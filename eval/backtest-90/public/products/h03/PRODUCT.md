# Ledgerleaf — a writing app that reads your whole book as you write and never writes a word of it for you

## Makers
- One solo developer (first name used in the launch post: Tomas). The launch post says this is his first product.
- No company, team, co-founders or funding are mentioned in the launch material.
- Launch channel: a "Show HN" post on Hacker News, signed personally by the maker, asking for feedback of any kind and saying he wants to build the product by iterating with the people who use it.

## What it is
Ledgerleaf is a writing app for long-form work (books, manuscripts). While you write, it reads the whole book and picks out its structure: characters, ideas, threads, and things left hanging. It shows what it finds pointed at the exact passages in your own words. It never writes, rewrites or inserts text into your work.

The motivating idea, in the maker's framing: people are worried their ability to write and think will wither if AI does the writing and thinking for them. Ledgerleaf is an attempt to use AI to strengthen human creativity and thinking rather than replace it, by giving writers new tools for the creative process instead of a way around it. The maker describes the interaction as a back-and-forth (a "dialectic") between the system and the writer: the system points things out, the writer responds.

The maker calls the launch version the first version of this idea that is fleshed out enough to share.

## Who it is for
- Writers of books and long manuscripts (fiction is the example used: the demo is a sample classic novel) who want help keeping track of their book's structure but do not want AI-generated prose.
- Writers who already draft in Word, Scrivener, Google Docs, Markdown or Obsidian and want to bring that draft in.
- Secondary, not yet a focus: people writing mathematics. The system can follow theorems and proofs and link their dependencies, but the maker says he has not made this a focus and is asking whether anyone is interested.

## Features
1. **Writing editor in the browser.** A writing app that runs in any browser. You can write directly in it.
2. **Import of existing drafts.** Bring in a draft from Word, Scrivener, Google Docs (exported as .docx), Markdown, or a whole Obsidian vault.
3. **Continuous reading of the book.** As you write, the app reads the whole book and notices what connects and what is left hanging. It picks out:
   - characters and "who is who";
   - ideas;
   - threads you raise, including threads you raise and never settle;
   - facts that don't agree between chapters;
   - passages a reader may stumble on;
   - repeated words.
   Each finding is pointed at your own words (the specific passage).
4. **Examples shown on the website (from a sample classic novel):**
   - Facts that don't agree: a character is said in one place to have been farming in one country, while an earlier passage has him last heard of in a different country.
   - Left open: a detail deduced early in the book is never confirmed when the thing later appears.
   - A word repeated: the same word used four times in one sentence.
5. **Responding to findings.** For each point it raises, you decide: take it up, set it aside, or mark it as deliberate. The app does not make the change for you.
6. **Side agent.** A conversational agent on the side, plugged into the same system, lets you ask questions about your book and trigger actions through conversation. It never writes into your work.
7. **Theorems and proofs (early, not a focus).** The system can follow theorems and proofs and string together their dependencies. There is no Lean support.
8. **Private books.** You can mark a book private; then nothing of it is sent to any AI.
9. **Export / deletion.** You can take all of your writing with you or delete it whenever you like.
10. **Sample book.** A sample book can be tried without bringing your own.
11. **Paid-plan extras (per pricing):** sync, multiple books, and ebook and print files (Writer plan and up).

## How it works
- Browser-based app; you sign in to an account.
- The app sends book text to AI to produce its reading of the book (inferred from the privacy wording: marking a book private means "nothing of it is sent to any AI"). Which AI models or providers are used is not stated in launch material.
- Data handling as stated by the maker:
  - Your writing is never used to train any AI, by the company or by anyone it works with.
  - Nobody at the company reads your book.
  - Private books: nothing is sent to any AI.
  - You can export all of it or delete it at any time.
- Where data is stored / hosted: Not stated in launch material.
- Architecture beyond the above (how findings are generated, whether an internal structure/graph of the book is kept): the maker says there is one "system" that the reading view and the side agent are both plugged into; no further detail is stated.

## Getting started
1. Open the website in any browser and click "Get started" (or try the sample book first).
2. Create an account / sign in.
3. Write in the app, or bring in an existing draft (Word, Scrivener, Google Docs as .docx, Markdown, or an Obsidian vault).
4. The app reads it and shows findings pointed at your passages; respond to each (take up / set aside / deliberate), or ask the side agent about your book.

- Requirements: a web browser. Desktop apps for Linux, Mac and Windows and mobile apps for iPhone and Android are described as "coming soon"; not available at launch.
- Accounts/keys: a Ledgerleaf account. No API keys or own AI accounts mentioned.
- Hardware: none stated.
- Time to first result: Not stated in launch material.

## Pricing and licence
- **Free — 0 euros:** the writing app in the browser, with one book.
- **Writer — 12 euros/month:** every book, sync, and ebook and print files.
- **Author — 29 euros/month:** everything in Writer, plus the app's reading of the book (the AI analysis). 14-day free trial.
- Note: by this pricing, the core "reads your book" feature sits in the Author plan; the free tier is the editor with one book.
- Launch offer: email the maker at the product's contact address for a code for 50% off.
- Licence: proprietary / closed source.

## Claims and numbers we will make at launch
- "It never writes a word for you" — never writes or rewrites a word of your book; the side agent never writes into your work.
- "Your writing is never used to train AI" — not by us or anyone we work with.
- Nobody at the company reads your book.
- Mark a book private and nothing of it goes to any AI.
- Works in any browser.
- Knows your whole book; points every finding at your own words.
- Built to strengthen your writing and thinking, not to do them for you.
- No performance numbers, accuracy figures or benchmarks are claimed.

## Known limitations
- First version; the maker calls it the first version of the idea fleshed out enough to share.
- Theorem/proof following exists but is not a focus; no Lean support.
- Native desktop and mobile apps are not yet available ("coming soon").

## What we have ready for launch
- Website with a landing page, sign-in, "Get started", Privacy, Terms and Contact pages.
- A sample book (a classic novel) to try, with example findings shown on the site.
- A Show HN post with the maker's own launch comment and a 50%-off code offer by email.
- No repo, demo video or docs are mentioned in the launch material.
