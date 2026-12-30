<picture>
  <source media="(max-width: 1011px) and (prefers-color-scheme: dark)" srcset="./assets/header-phone-dark.svg">
  <source media="(max-width: 1011px)" srcset="./assets/header-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg">
  <img src="./assets/header-light.svg" width="100%" alt="Vijay Sai Chigullapally, AI Full Stack Engineer. I care about the part after the demo: does it still work when something fails, and can I prove it's good? A diagram shows a request whose primary model fails and is answered by a fallback.">
</picture>

I build AI products end to end: the LLM features people use, the services behind them, and the data pipelines that feed them.

**Open to full-time AI full stack, AI/ML, GenAI and data engineering roles in the US.** Based in Dallas, TX, and open to relocation.<br>
[vijaysaichigullapally1@gmail.com](mailto:vijaysaichigullapally1@gmail.com)

## Megatron

**A desktop control center for Claude Code.** [Website](https://www.getmegatron.app/) · [Source](https://github.com/Megatron-HQ/Megatron)

It finds every skill, plugin and MCP server on your machine, checks them for problems, and shows what your sessions cost. Skill checks run locally, with no LLM calls. I co-created it and have written <!-- live:megatron_commits -->381<!-- /live --> of its commits.

**Latest release:** <!-- live:megatron_version --><a href="https://github.com/Megatron-HQ/Megatron/releases/tag/v0.8.2">v0.8.2</a><!-- /live -->, <!-- live:megatron_released -->Dec 30, 2026<!-- /live --> · **<!-- live:megatron_release_count -->20<!-- /live --> releases** since <!-- live:megatron_first_release -->Nov 8, 2026<!-- /live --> · macOS and Windows<br>
Electron, React, TypeScript, SQLite

<a href="https://www.getmegatron.app/"><img src="./assets/megatron-app.png" width="100%" alt="Megatron listing Claude Code skills with their lint status, source, token estimate and number of uses"></a>

## Selected work

<table>
<tr>
<td width="50%" valign="top">

**[LedgerFlow](https://github.com/vijaysai1102/LedgerFlow)**

A simulated digital bank with a double-entry ledger and transfers that are safe to retry. Under a 25-user load test, I cut p95 for transaction history **from <!-- live:ledgerflow_before -->18.1s<!-- /live --> to <!-- live:ledgerflow_after -->0.55s<!-- /live -->**.

<sub>Java, Spring Boot, Kafka, PostgreSQL, React<br>Updated <!-- live:ledgerflow_updated -->Dec 23, 2026<!-- /live --></sub>

</td>
<td width="50%" valign="top">

**[FulfillOps](https://github.com/vijaysai1102/FulfillOps)**

Order, stock and shipment management across warehouses. **<!-- live:fulfillops_services -->Six<!-- /live --> services** coordinate through Kafka, and a saga keeps orders and stock consistent when one of them crashes.

<sub>Java, Spring Boot, Kafka, Redis, Kubernetes, React<br>Updated <!-- live:fulfillops_updated -->Dec 23, 2026<!-- /live --></sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

**[F1 Regulations RAG](https://github.com/vijaysai1102/F1_Spec_RAG_Agent)** · [demo](https://f1-spec-rag-agent.streamlit.app/)

Answers questions about Formula 1's technical rules and **cites the official PDF page**. Covers <!-- live:f1_rulebooks -->2026 (Issue 21) and 2027 (Issue 4)<!-- /live -->.

<sub>Python, LangChain, Gemini, ChromaDB<br>Updated <!-- live:f1_updated -->Dec 9, 2026<!-- /live --></sub>

</td>
<td width="50%" valign="top">

**[Living Campus](https://github.com/vijaysai1102/Living-Campus)** · [demo](https://vijaysai1102-ai-npc-agent-app-fjs6j1.streamlit.app/)

A campus where AI characters remember you between sessions and gossip about you. Each one tracks **<!-- live:campus_emotions -->6<!-- /live --> emotions and <!-- live:campus_relationships -->4<!-- /live --> relationship scores** that change how it replies.

<sub>Python, Groq, SQLite, Streamlit<br>Updated <!-- live:campus_updated -->Dec 7, 2026<!-- /live --></sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

**[PneumoNet](https://github.com/vijaysai1102/Biomedical_Image_Classifier)** · [demo](https://huggingface.co/spaces/Vijaysai16/pneumonet)

Detects pneumonia in chest X-rays with **<!-- live:pneumonet_recall -->98.2%<!-- /live --> recall** on the test set, and highlights the image regions behind each prediction.

<sub>PyTorch, ResNet50, Grad-CAM, SHAP, LIME<br>Updated <!-- live:pneumonet_updated -->Apr 26, 2026<!-- /live --></sub>

</td>
<td width="50%" valign="top">

**[PingBack](https://github.com/vijaysai1102/PingBack)** · [npm](https://www.npmjs.com/package/pingback-cli)

Sends a desktop alert when Claude Code is waiting for you, on Windows and macOS. **<!-- live:pingback_version -->v0.1.0<!-- /live --> on npm** as `pingback-cli`.

<sub>TypeScript, Node.js<br>Updated <!-- live:pingback_updated -->Dec 7, 2026<!-- /live --></sub>

</td>
</tr>
</table>

## Open source

Merged into [Orca](https://github.com/stablyai/orca), an app for running coding agents side by side (<!-- live:orca_stars -->223k<!-- /live --> stars):

<!-- live:orca_pull_requests -->
- [fix(ssh): say when a ProxyCommand or jump host is why SSH failed](https://github.com/stablyai/orca/pull/80914)
- [fix(bots): keep activity in place when selecting an item title](https://github.com/stablyai/orca/pull/68909)
<!-- /live -->

## Stack

**AI and ML:** LLM agents, RAG, MCP, LangChain, LangGraph, PyTorch, scikit-learn, XGBoost<br>
**Full stack:** TypeScript, React, Next.js, Node.js, Python, FastAPI, Java, Spring Boot, Electron<br>
**Data:** SQL, PostgreSQL, Snowflake, BigQuery, Kafka, Spark, dbt, Airflow, Redis, Pinecone<br>
**Cloud and delivery:** AWS, Google Cloud, Docker, Kubernetes, GitHub Actions

## Education

**M.S. Computer Science**, University of North Texas, 2026. GPA 4.0/4.0.<br>
**B.Tech Computer Science and Engineering**, Mahatma Gandhi Institute of Technology, 2024. Founded CODE-MGIT, the institute's coding club.
