# Kestrel — Train custom evals and guardrails for your AI agent from a plain-language description

## Makers
Kestrel is built by Kestrel Labs, a startup with people in the United States and Israel. The launch is being introduced by one team member (Noam, on the team). He says the team spent the past year on the research underneath the product, and that this research is public. Funding: Not stated in launch material.

The team also has a research track record. They publish papers and blog posts on evaluating and running generative AI in production. Earlier public work includes an open agent-evaluation framework (published January 2025) and a study on measuring user satisfaction with AI agents by tracking emotional change across a conversation (December 2025). The day before launch (April 28, 2026) they published a new research piece describing how to turn any policy prompt into an accurate, efficient guardrail. That is the method behind the evals and guardrails product launching now. The website links to papers and an "Open source" section.

## What it is
Kestrel is a platform for making AI agents reliable in production. The company pitches it as a "trust platform for AI agents" with two product lines:

1. **Simulation**: generates realistic, multi-turn test scenarios for an agent before and during development.
2. **Evals & Guardrails** (the focus of this launch): you describe in plain language what your agent should and should not do. The platform then trains and deploys a custom small language model (SLM) that acts as an evaluator (eval) or a real-time blocker (guardrail) for that behaviour. You need no labeled data and no annotation pipeline.

We call the evals-and-guardrails workflow "vibe-training": going from a task description to a production-grade eval or guardrail.

Our core argument is about the common practice of using a large LLM as a judge (for example GPT-5 as judge). In our view it never fully converges, breaks on edge cases, and is too slow and expensive at scale (around 100ms per call). So teams evaluate only a sample of interactions, and failures in the unsampled traffic go unseen. A small, task-specific model is cheap and fast enough to run on every interaction.

## Who it is for
- Teams building and shipping AI agents (chat, voice, document-handling agents) who need to evaluate and protect them in production.
- Teams currently using LLM-as-a-judge or other basic scorers and finding them inaccurate, costly or too slow to run on all traffic.
- Teams with business-specific policies that generic scorers don't capture.
- The website talks to enterprise production teams ("Get a demo") as well as individual developers ("Try it free").

## Features
1. **Describe-to-model eval/guardrail creation.** The user writes a task description or policy prompt: what the agent should and should not do. The website calls this an "intuitive experience of prompt → SLM creation." No labeled data or annotation is needed.
2. **Automatic training data generation.** From the description, the platform generates its own training data for the eval or guardrail.
3. **Multi-agent debate validation.** The generated training data is validated through a multi-agent debate process before it is used for training.
4. **Custom small language model deployment.** The platform trains and deploys a custom SLM for the use case "in minutes." The output is an eval or guardrail model.
5. **Evals for monitoring.** Score production agent interactions to find failures. We say the model is accurate and cheap enough to run on every interaction rather than a sample.
6. **Guardrails for prevention.** Block policy violations and other "production mess-ups" in real time, with inference latency under 100ms.
7. **Simulation (second product line).** Generates realistic scenarios to test agents:
   - simulated, challenging multi-turn interactions;
   - multi-modal by design: voice, documents and more;
   - fully tailored to the customer's product and policies;
   - automated through CI/CD workflows;
   - expands coverage of production edge cases.
   Detailed inputs and outputs of the simulation product: Not stated in launch material.

## How it works
- **Input:** a natural-language description of desired and forbidden agent behaviour (a policy prompt).
- **Data synthesis:** the platform generates training examples from that description.
- **Validation:** a multi-agent debate process checks the generated data.
- **Training:** a custom small language model is trained on the validated data. The method follows our April 2026 research on turning policy prompts into accurate, efficient guardrails.
- **Deployment:** the platform deploys the SLM, which serves as an eval or guardrail at under 100ms per call.
- **Infrastructure:** in a September 2025 blog post we describe using NVIDIA Nemotron models and NVIDIA NIM software to speed up getting LLM agents into production. Which base models the launch-day SLMs use is not stated beyond this.
- **Hosting and where data goes:** Not stated in launch material. We do not say whether models run in our cloud or can be self-hosted, or how customer agent traffic and policies are stored. The website has a privacy policy and terms of service.
- **Integration method (SDK, API, supported agent frameworks):** Not stated in launch material.

## Getting started
1. Go to the Kestrel web app and sign up (free to try). Account requirements beyond signup: Not stated in launch material.
2. Describe what your agent should and should not do.
3. The platform generates and validates training data, then trains and deploys a custom SLM "in minutes."
4. Use the resulting eval or guardrail on your agent's interactions.

Enterprise users can also book a demo with the team.

- Requirements, API keys, supported OS/hardware: Not stated in launch material. It is a hosted web platform; no local install is described.
- Time to first result: "minutes" from description to deployed model, as stated.

## Pricing and licence
- Free to try. There is an enterprise tier, negotiated separately. The website has a Pricing page, but specific prices were not given in the launch material.
- Proprietary, closed-source platform. The company does publish research papers and has an "Open source" section on its website for separate research projects.

## Claims and numbers we will make at launch
Evals & Guardrails, compared against a frontier-LLM judge. The launch post says the comparison is against a GPT-5 LLM-as-judge; the website labels it "vs GPT-5-mini":
- More than **43% fewer failures** (failure rate reduction).
- More than **8x lower cost**.
- **Under 100ms** inference latency.
- "State of the art accuracy" and "disruptive cost."
- Deploys a custom model "in minutes" from a task description, with no labeled data.
- Good enough to run on every interaction, not just a sample.

Simulation (website headline figures, stated without further context):
- **15x** production edge-case coverage expansion.
- **7x** shorter time to production.
- **100x** reduction in policy violations and hallucinations.

General: "research-backed," "real-world production ready," and "eliminate the speed vs. safety tradeoff" in AI development.

## Known limitations
None stated by the makers in the launch material.

## What we have ready for launch
- Product Hunt launch with a maker comment from a team member.
- Free self-serve web app.
- Marketing website with product pages (Simulation; Evals & Guardrails), Pricing, About, Careers, and "Get a demo" / "Get started" calls to action.
- Research section: blog, papers, and an open-source area. This includes the new guardrail research paper published the day before launch, plus earlier papers and posts on agent evaluation, user-satisfaction measurement and NVIDIA-based deployment.
- Demo video and docs: Not stated in launch material.
