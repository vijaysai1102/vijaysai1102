<div align="center">

# Vijay Sai Chigullapally

**AI Full Stack Engineer** &nbsp;·&nbsp; LLM products, agentic systems &amp; the data behind them

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <img src="./assets/hero-light.svg" alt="building autonomous AI systems that run without me" width="760" />
</picture>

![Open to Work](https://img.shields.io/badge/Open%20to%20Work-Full--Time%20%C2%B7%20US-0D9488?style=flat-square)
![Location](https://img.shields.io/badge/Texas%2C%20USA-Open%20to%20relocation-475569?style=flat-square&logo=googlemaps&logoColor=white)
![Education](https://img.shields.io/badge/M.S.%20Computer%20Science-UNT%20%C2%B7%20GPA%204.0-475569?style=flat-square&logo=googlescholar&logoColor=white)
[![Email](https://img.shields.io/badge/Email-EA4335?style=flat-square&logo=gmail&logoColor=white)](mailto:vijaysaichigullapally1@gmail.com)

</div>

I build AI products end to end: the LLM features users touch, the Python and TypeScript services behind them, and the data pipelines that prove they work. I'm looking for a full-time **AI Full Stack**, **AI/ML** or **GenAI Engineer** role in the US where I can ship from day one.

## What I bring to a team

| | Proof |
|---|---|
| **Ship production AI fast** | **301 merged pull requests in 9 weeks** at NovaChat AI, across a Python backend and a Next.js dashboard |
| **Tie AI work to revenue** | A human-in-the-loop review console whose paid messages convert at **42% vs 6.6%** for AI-only offers (**6.3×**) |
| **Run AI at scale** | Scheduled AI messaging that delivered **~2.9M messages** across 4,400+ automated runs |
| **Build data people can trust** | An hourly earnings sync over a **214K-row** sales ledger for 270+ accounts, with a reconcile check that proves the numbers agree |
| **Take a product from zero to users** | Co-founded **Megatron**: 10 releases in 4 weeks, 335 downloads, macOS + Windows installers, 115 test files in CI |
| **ML depth, not just APIs** | PyTorch research at UNT, and a ResNet50 X-ray classifier at **98.2% recall**, deployed live |

## Featured work

### [Megatron](https://github.com/Megatron-HQ/Megatron) &nbsp;·&nbsp; desktop control center for Claude Code

<a href="https://www.getmegatron.app/"><img src="./assets/megatron-app.png" alt="Megatron's skill inventory: lint status, source, token estimates and usage for each Claude Code skill" width="100%" /></a>

A local-first desktop app that inventories Claude Code skills, plugins and MCP servers, lints them, and turns session transcripts into usage, token and cost analytics. No telemetry and no LLM calls: everything is indexed on your machine.

- **My role:** co-founder; wrote ~59% of the app's commits and built [getmegatron.app](https://www.getmegatron.app/) almost entirely, including a live in-browser demo that runs the real interface on sample data.
- **Built:** a multi-source skill scanner with five deterministic lint rules, a transcript-ingestion pipeline with double-count-safe cost attribution, an 8-panel usage dashboard, and plugin/MCP management through the Claude CLI.
- **Shipped:** v0.1.0 → v0.6.1 in four weeks, a Homebrew cask, a one-line installer, a Windows installer, auto-updates, and 4 CI workflows.
- **Stack:** Electron · React 19 · TypeScript · SQLite · Tailwind CSS v4

```sh
brew install --cask megatron-hq/tap/megatron
```

### NovaChat AI &nbsp;·&nbsp; AI chat platform for 700+ creators <sub>(private codebase)</sub>

As an AI Full Stack Engineer I merged 301 pull requests between October and December 2026, in a Python/FastAPI backend and a TypeScript/Next.js dashboard on Supabase Postgres.

- **Human Review console:** reviewers step into live AI conversations with AI-drafted replies, translation, saved scripts and timed per-fan AI pauses. Paid messages sent from review convert at 42% vs 6.6% for AI-only offers, at about twice the price and 12× the revenue per message.
- **Mass Messages, built end to end:** scheduled AI-written messages that read one-to-one, adopted by 29 creators. They grew from 3 to ~1,460 automated runs a week in five weeks and delivered ~2.9M messages.
- **Account Analytics:** bounded Postgres functions, an hourly earnings sync and a read-only reconcile check so cards, charts and lists always agree.
- **Fan sync:** rebuilt around a new sync covering 35K+ subscribers and 95K+ followers across 350+ creator accounts, with a per-fan AI on/off switch.
- **Reliability and security:** Telegram alert delivery hardened to ~0.7% failure across 20.7K alerts; an internal secret required on 27 previously open backend routes, rolled out in report mode first.

### More projects

| Project | What it does | Stack |
|---|---|---|
| [**F1 Regulations RAG**](https://github.com/vijaysai1102/F1_Spec_RAG_Agent) · [demo](https://f1-spec-rag-agent.streamlit.app/) | Answers questions on the 2026 and 2027 FIA technical rules with article-level citations to the official PDFs | Gemini · ChromaDB · Streamlit |
| [**Silver Predictor**](https://github.com/vijaysai1102/silver-predictor) · [live](https://vijaysai1102.github.io/silver-predictor/) | Five LLM specialist agents plus an XGBoost ensemble publish a forecast every weekday, fully automated | XGBoost · Groq · GitHub Actions |
| [**PneumoNet**](https://github.com/vijaysai1102/Biomedical_Image_Classifier) · [demo](https://huggingface.co/spaces/Vijaysai16/pneumonet) | Pneumonia detection from chest X-rays (98.2% recall, ~0.975 ROC-AUC), explained with Grad-CAM, SHAP and LIME | PyTorch · ResNet50 · Gradio |
| [**Living Campus**](https://github.com/vijaysai1102/Living-Campus) · [demo](https://vijaysai1102-ai-npc-agent-app-fjs6j1.streamlit.app/) | AI characters with persistent memory, emotions and relationships that change with every conversation | Groq · SQLite · Streamlit |
| [**New-grad Job Scanner**](https://github.com/vijaysai1102/newgrad-job-scanner) | Agent skill that scans ~85K live postings across ~1,300 ATS boards for genuinely new early-career roles | Python · ATS APIs |
| [**PingBack**](https://github.com/vijaysai1102/PingBack) | Desktop alerts when Claude Code needs you, on Windows and macOS; published on npm as `pingback-cli` | TypeScript · Node CLI |

## Recently shipped

<!-- recently-shipped:start -->
<table><tr><td valign="top" width="50%">

**Latest releases**

- [Megatron v0.6.1](https://github.com/Megatron-HQ/Megatron/releases/tag/v0.6.1) · 2026-12-03
- [Megatron v0.5.1](https://github.com/Megatron-HQ/Megatron/releases/tag/v0.5.1) · 2026-11-25
- [Megatron v0.5.0](https://github.com/Megatron-HQ/Megatron/releases/tag/v0.5.0) · 2026-11-24
- [PingBack v0.1.0](https://github.com/vijaysai1102/PingBack/releases/tag/v0.1.0) · 2026-08-13
- [world-cup-2026-cst-tracker v1.1.0](https://github.com/vijaysai1102/world-cup-2026-cst-tracker/releases/tag/v1.1.0) · 2026-05-29

</td><td valign="top" width="50%">

**Recently updated**

- [silver-predictor](https://github.com/vijaysai1102/silver-predictor) · Automated multi-agent daily silver price predictor (SI=F + SLV) — XGBoost ensemble + 5 LL…
- [F1_Spec_RAG_Agent](https://github.com/vijaysai1102/F1_Spec_RAG_Agent) · Ask questions about the 2026 and 2027 FIA Formula 1 Technical Regulations with article an…
- [PingBack](https://github.com/vijaysai1102/PingBack) · Never miss when Claude Code needs you. PingBack runs locally in the background and sends…
- [Living-Campus](https://github.com/vijaysai1102/Living-Campus) · AI-powered NPC chat set on a university campus. NPCs remember you, feel emotions and evol…
- [Megatron](https://github.com/Megatron-HQ/Megatron) · Megatron: The local-first desktop app for tracking and managing your Claude Code setup.

</td></tr></table>
<!-- recently-shipped:end -->

<sub>Updated daily by a GitHub Action from public releases and repositories.</sub>

## Experience

- **NovaChat AI** · AI Full Stack Engineer · 2026 · 301 merged PRs across AI messaging, human review, analytics and fan sync
- **University of North Texas** · Research Assistant, Machine Learning · 2025–2026 · CNN and Transformer optimization in PyTorch, with quantization and pruning for edge inference
- **Saras Analytics** · Software Engineer (incl. internship) · 2022–2024 · Node.js/TypeScript services and Kafka pipelines over 100M+ e-commerce records

## Stack

**AI & LLMs** · LLM agents · RAG · Model Context Protocol · LangChain · Gemini · Claude · Groq · ChromaDB<br>
**ML** · Python · PyTorch · TensorFlow · scikit-learn · XGBoost · PyMC<br>
**Full stack** · TypeScript · React · Next.js · Node.js · FastAPI · Electron · Tailwind CSS<br>
**Data & cloud** · PostgreSQL · Supabase · SQLite · Snowflake · BigQuery · Kafka · Spark · dbt · AWS · GCP · Docker · GitHub Actions

## Education

**M.S. Computer Science**, University of North Texas · May 2026 · GPA 4.0<br>
**B.Tech Computer Science** (minor in Data Science), Mahatma Gandhi Institute of Technology · 2024 · GPA 3.8

Certifications: Model Context Protocol: Hands-On with Agentic AI · Machine Learning with Python · ETL in Python and SQL

<div align="center">

### Let's build something

I'm available for full-time roles in the US and open to relocation. Email is the fastest way to reach me.

[![Email](https://img.shields.io/badge/vijaysaichigullapally1@gmail.com-EA4335?style=flat-square&logo=gmail&logoColor=white)](mailto:vijaysaichigullapally1@gmail.com)

</div>
