<p>
<picture>
  <source media="(max-width: 1011px) and (prefers-color-scheme: dark)" srcset="./assets/header-phone-dark.svg">
  <source media="(max-width: 1011px)" srcset="./assets/header-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg">
  <img src="./assets/header-light.svg" width="100%" alt="Vijay Sai builds AI products end to end. I care about the part after the demo: does it still work when something fails, and can I prove it's good? Vijay Sai Chigullapally, said chih-GUL-uh-puh-lee, is an AI Full Stack Engineer in Dallas, TX, with an M.S. in Computer Science and a 4.0 GPA.">
</picture>
</p>

I test AI on examples it hasn't seen, keep a person in the loop where mistakes matter, and publish weak results next to strong ones.

**Open to full-time AI full stack, AI/ML, GenAI and data engineering roles in the US.** Based in Dallas and open to relocation.<br>
Email me: [vijaysaichigullapally1@gmail.com](mailto:vijaysaichigullapally1@gmail.com)

## Megatron

**A desktop control center for Claude Code skills, agents, plugins, MCP servers, settings and usage.** I use Claude Code every day, and my setup kept growing. I wanted one place to see what I had, what was broken and what it was costing me, so I co-founded Megatron.

<a href="https://www.getmegatron.app/"><img src="./assets/megatron-app.png" width="100%" alt="Megatron’s Overview with sample data: 9 problems and 8 suggestions in a Claude Code setup, such as a skipped agent, a credential written in a configuration file and a hook whose script is missing"></a>

**Latest release:** <!-- live:megatron_version --><a href="https://github.com/Megatron-HQ/Megatron/releases/tag/v0.12.0">v0.12.0</a><!-- /live -->, <!-- live:megatron_released -->Jan 1, 2027<!-- /live --> · **<!-- live:megatron_release_count -->23<!-- /live --> releases** since <!-- live:megatron_first_release -->Nov 8, 2026<!-- /live --> · **<!-- live:megatron_commits -->440<!-- /live --> commits** by me · **50+ users** on macOS and Windows<br>
Electron, React, TypeScript, SQLite · [Website](https://www.getmegatron.app/) · [Source](https://github.com/Megatron-HQ/Megatron)

## Selected work

<table>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/vijaysai1102/LedgerFlow"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/ledgerflow-dark.svg"><img src="./assets/ledgerflow-light.svg" width="100%" alt="A transfer recorded as a debit for Alice and a matching credit for Bob"></picture></a>

### [LedgerFlow](https://github.com/vijaysai1102/LedgerFlow)

A simulated digital bank where every transfer is a balanced debit and credit, and a retry never moves money twice. I cut p95 for transaction history **from <!-- live:ledgerflow_before -->18.1s<!-- /live --> to <!-- live:ledgerflow_after -->0.55s<!-- /live -->** in a 25-user load test.

<sub>Java, Spring Boot, Kafka, PostgreSQL, React<br>Updated <!-- live:ledgerflow_updated -->Dec 23, 2026<!-- /live --></sub>

</td>
<td width="50%" valign="top">

<a href="https://github.com/vijaysai1102/FulfillOps"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/fulfillops-dark.svg"><img src="./assets/fulfillops-light.svg" width="100%" alt="Simultaneous orders, with one in four reserved and the rest refused because stock ran out"></picture></a>

### [FulfillOps](https://github.com/vijaysai1102/FulfillOps)

Order and stock management that survives a crash halfway through an order. <!-- live:fulfillops_services -->Six<!-- /live --> services coordinate over Kafka. I sent <!-- live:fulfillops_orders -->200<!-- /live --> orders at once for <!-- live:fulfillops_units -->50<!-- /live --> units: **<!-- live:fulfillops_confirmed -->50<!-- /live --> confirmed, <!-- live:fulfillops_oversold -->none<!-- /live --> oversold**.

<sub>Java, Spring Boot, Kafka, Redis, Kubernetes, React<br>Updated <!-- live:fulfillops_updated -->Dec 23, 2026<!-- /live --></sub>

</td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/vijaysai1102/F1_Spec_RAG_Agent"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/f1-dark.svg"><img src="./assets/f1-light.svg" width="100%" alt="The same article found in the 2026 and 2027 rulebooks, with an answer that cites both"></picture></a>

### [F1 Regulations RAG](https://github.com/vijaysai1102/F1_Spec_RAG_Agent)

Ask about Formula 1's technical rules, or compare two seasons. Answers **cite the official PDF page**. Covers <!-- live:f1_rulebooks -->2026 (Issue 21) and 2027 (Issue 4)<!-- /live -->.<br>[Try the demo](https://f1-spec-rag-agent.streamlit.app/)

<sub>Python, LangChain, Gemini, ChromaDB<br>Updated <!-- live:f1_updated -->Dec 9, 2026<!-- /live --></sub>

</td>
<td width="50%" valign="top">

<a href="https://github.com/vijaysai1102/Living-Campus"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/living-campus-dark.svg"><img src="./assets/living-campus-light.svg" width="100%" alt="You make the professor a promise. The professor remembers it, and a friend hears about it"></picture></a>

### [Living Campus](https://github.com/vijaysai1102/Living-Campus)

AI characters who remember you between conversations and gossip about you. Each tracks **<!-- live:campus_emotions -->6<!-- /live --> emotions and <!-- live:campus_relationships -->4<!-- /live --> relationship scores** that change how they reply.<br>[Try the demo](https://vijaysai1102-ai-npc-agent-app-fjs6j1.streamlit.app/)

<sub>Python, Groq, SQLite, Streamlit<br>Updated <!-- live:campus_updated -->Dec 7, 2026<!-- /live --></sub>

</td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/vijaysai1102/Biomedical_Image_Classifier"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/pneumonet-dark.svg"><img src="./assets/pneumonet-light.svg" width="100%" alt="An illustrated chest X-ray explained by Grad-CAM, SHAP and LIME"></picture></a>

### [PneumoNet](https://github.com/vijaysai1102/Biomedical_Image_Classifier)

Finds pneumonia in chest X-rays with **<!-- live:pneumonet_recall -->98.2%<!-- /live --> recall** on the test set, then shows what drove each prediction, three ways. Educational, not a medical device.<br>[Try the demo](https://huggingface.co/spaces/Vijaysai16/pneumonet)

<sub>PyTorch, ResNet50, Grad-CAM, SHAP, LIME<br>Updated <!-- live:pneumonet_updated -->Apr 26, 2026<!-- /live --></sub>

</td>
<td width="50%" valign="top">

<a href="https://github.com/vijaysai1102/PingBack"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/pingback-dark.svg"><img src="./assets/pingback-light.svg" width="100%" alt="A terminal waiting for permission, and a desktop notification saying Claude needs you"></picture></a>

### [PingBack](https://github.com/vijaysai1102/PingBack)

Tells you when Claude Code is waiting, so a long task doesn't sit idle while you're in another window. Runs on Windows and macOS. **<!-- live:pingback_version -->v0.1.0<!-- /live --> on npm.**<br>[Install `pingback-cli`](https://www.npmjs.com/package/pingback-cli)

<sub>TypeScript, Node.js<br>Updated <!-- live:pingback_updated -->Dec 7, 2026<!-- /live --></sub>

</td>
</tr>
</table>

**Also worth a look**

- [Silver Predictor](https://github.com/vijaysai1102/silver-predictor): five LLM agents and an XGBoost model forecast silver every weekday. It calls the direction right <!-- live:silver_accuracy -->52.2%<!-- /live --> of the time, against <!-- live:silver_baseline -->50%<!-- /live --> for a naive guess. [Dashboard](https://vijaysai1102.github.io/silver-predictor/)
- [WeatherScope AI](https://github.com/vijaysai1102/WeatherScope-AI): global weather forecasts, with the strong result (R² <!-- live:weather_temperature -->0.936<!-- /live --> for temperature) next to the weak one (<!-- live:weather_precipitation -->0.010<!-- /live --> for precipitation). [Demo](https://weatherscope-ai.streamlit.app/)
- [New-grad Job Scanner](https://github.com/vijaysai1102/newgrad-job-scanner): an agent skill that reads <!-- live:scanner_postings -->85k+<!-- /live --> live postings on about <!-- live:scanner_boards -->1,300<!-- /live --> job boards to find roles that are really new.

## What I can build

| Area | What I build | Tools |
| :-- | :-- | :-- |
| **Agents** | AI that splits up a job, checks its own work and hands over to a person when it matters. | LangChain, LangGraph, MCP, RAG, Claude, Gemini |
| **Models** | Models that show why they made a call. | PyTorch, TensorFlow, scikit-learn, XGBoost |
| **Data** | Pipelines that get the right data to the right place, and catch what's wrong on the way. | SQL, Snowflake, BigQuery, dbt, Airflow, Spark, Kafka |
| **Backend** | Services that stay correct when a step fails or a message arrives twice. | Python, FastAPI, Java, Spring Boot, PostgreSQL, Redis |
| **Interface** | Screens that make a complicated system easy to use. | TypeScript, React, Next.js, Electron |
| **Delivery** | Tested, containerized and shipped automatically. | Docker, Kubernetes, AWS, Google Cloud, GitHub Actions |

## Open source

Merged into [Orca](https://github.com/stablyai/orca), an app for running coding agents side by side (<!-- live:orca_stars -->230k<!-- /live --> stars):

<!-- live:orca_pull_requests -->
- [fix(ssh): say when a ProxyCommand or jump host is why SSH failed](https://github.com/stablyai/orca/pull/80914)
- [fix(bots): keep activity in place when selecting an item title](https://github.com/stablyai/orca/pull/68909)
<!-- /live -->

## Background

**M.S. Computer Science**, University of North Texas, 2026. GPA 4.0/4.0.<br>
**B.Tech Computer Science and Engineering**, Mahatma Gandhi Institute of Technology, 2024. My college had plenty of coders but nowhere for them to meet and build together, so I founded its coding club, CODE-MGIT.

Call me Vijay. Even off the clock I'm usually building, mostly tools that help other engineers like me. Megatron started that way.
