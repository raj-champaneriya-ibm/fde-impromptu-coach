# FDE Learn

FDE Learn is a project-based track that takes a software architect into first-principles AI engineering for the
Forward Deployed Engineer role. **You get a topic every morning or two. You learn it, build it, explain it on video and
ship it. Each project ends with an article on [rajc.work](https://rajc.work).**

A day has five steps:

1. **05:50.** A topic drops into your public repo.
2. **06:00.** A Google Calendar event shows the whole task and its time.
3. **You learn it and build it** as a notebook, code or an Excalidraw diagram. Then you record a video of 5 minutes or
   less, in two takes at most.
4. **You ship it** with `fde-coach learn done --video <YouTube link>`. The coach pushes the journal, the video and the
   progress table to GitHub, and sets the video's title, description and thumbnail.
5. **If you finish early,** `fde-coach learn next` drops the next topic.

A topic is due at the drop after its last morning, and it gets 1 to 3 mornings. A missed topic comes back at minimum
scope. At the end of each project you ship the article with `fde-coach learn done --article <live link on rajc.work>`.

**Pace.** You work 8 hours a week, at 80 minutes a morning from Monday to Saturday. The track is about 114 hours of
work, estimated topic by topic from its content. It takes 14 weeks if you start the next topic whenever you finish
early, and 18 weeks if you use every morning the schedule allows. Plan on 3 to 4 months. The curriculum explains the
method.

## The track: 53 topics in 6 projects

| # | Project | What you build | Maths you meet |
|---|---|---|---|
| 1 | Measure before you believe | A support assistant for a fictional broadband company, built three ways (rules, one call, an agent loop from scratch) and measured with error bars | fractions, error bars, percentiles |
| 2 | Grounding: meaning as numbers and enterprise context | Semantic search in NumPy, recall@k, chunking, a vector database comparison, RAG in versions B and C, and an ablation of ontology, vectors and both | vectors, dot product, cosine |
| 3 | Evals that run without you | An LLM judge calibrated against your labels, paired comparisons, simulated customers, broken tools, OpenTelemetry traces, a pytest-bdd CI gate, drift alerts and a vendor eval comparison | kappa, bootstrap, McNemar, PSI |
| 4 | A production-shaped full-stack agent | An MCP server, an Agent Skill and `AGENTS.md`, a managed cloud runtime, a React approval console, agent identity and Cedar policy, a red-team and a capped frontier run | paired differences |
| 5 | Inside the model | Tokens and cost, softmax and temperature, attention and long context, hallucinations, what training changes, a calculator for build, tune or retrieve, and six executive diagrams | ratios, softmax, gradient descent |
| 6 | The 6-week enterprise engagement | Discovery, a security review pack, the final ADR, a headline-first readout, a handover kit and a recorded 45-minute live rehearsal | none new |

micrograd and the tiny GPT are in an optional, unscheduled track at the end of the curriculum.

Every project ends with an **article**. You write about 300 words from memory first, with no notes and no AI. Then you
write 800 to 1,500 words with your real numbers and publish them on rajc.work from a Hugo-ready starter.

[references/curriculum.md](references/curriculum.md) has every resource and time estimate. The resources are free and
chosen for clear English and visuals: 3Blue1Brown (its lessons have text versions), Andrej Karpathy's lectures (split
into chapters of about 20 minutes), Google's ML Crash Course and Technical Writing One, Anthropic's engineering posts,
Hamel Husain on evals, and the vendor docs for MCP, Agent Skills, OpenTelemetry, Azure AI Foundry and Cedar.

Models run locally with Ollama by default. From project 3, each project may use one cloud budget for a managed runtime,
a cloud evaluator or the frontier run. Set a hard monthly spending cap first, and estimate under a fifth of it before
you run. Dry-run the API path for free against your own Ollama. Cached answers make re-runs free.

## Set-up

[SKILL.md](SKILL.md) has the full steps under **Set-up**. In short:

```bash
bash fde-impromptu-coach/install.sh                      # also links this skill for GitHub Copilot and Claude Code
git clone https://github.com/<you>/continuous-learning ~/Code/continuous-learning
fde-coach learn init --repo ~/Code/continuous-learning   # add --start today to begin now
cd ~/Code/continuous-learning/fde-first-principles && uv sync && ollama pull qwen3:4b
fde-coach config --set 'learner_context=Backend engineer who knows Azure; new to linear algebra'
```

The last line is optional. The agent uses it to choose examples and the level of the maths. It stays in
`~/FDE-Impromptu/config.json` and never goes into the learning repo. The speaking practices use the same setting for
your questions and cases.

Then say one of these to GitHub Copilot or Claude Code: **"what's today's topic?"**, **"I'm stuck"** or **"ship it"**.

## Commands

| Command | What it does |
|---|---|
| `fde-coach learn today` | Shows today's task, the hours left and what is still missing to ship |
| `fde-coach learn done --video URL` | Ships a topic. It checks the work, writes the journal, commits, pushes and updates the calendar. Options are `--partial` and `--no-video`. |
| `fde-coach learn done --article URL` | Ships a project's article from its live link on rajc.work. An article cannot ship partial. |
| `fde-coach learn next` | Drops the next topic now, when you finish early |
| `fde-coach learn video` | Writes your video's title, description and thumbnail. Shipping sets them on YouTube. |
| `fde-coach learn status` | Shows topics shipped, the streak, the current topic, and the push and calendar state |
| `fde-coach learn pause --until DATE` | Pauses for travel or illness, so nothing counts as missed |
| `fde-coach learn resume` | Ends a pause early |
| `fde-coach learn drop` | Drops today's topic now. The 05:50 agent runs this. |
| `fde-coach learn sync` | Tries a failed push and the calendar events again |
