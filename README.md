<a name="top"></a>

<a href="https://ratneshwarpandey12220865.github.io/"><img src="hero.svg" width="100%" alt="Ratneshwar Pandey — I build multi-agent AI systems that cite their sources, and the data, full-stack and cloud plumbing that gets them to production. Open to full-time roles, Bhopal, India."/></a>

<p align="center">
  <a href="https://ratneshwarpandey12220865.github.io/"><b>▶ Interactive portfolio</b></a> ·
  <a href="#new"><b>Just shipped</b></a> ·
  <a href="#projects"><b>Projects</b></a> ·
  <a href="#guess"><b>Guess the result</b></a> ·
  <a href="#stack"><b>Stack</b></a> ·
  <a href="#experience"><b>Experience</b></a> ·
  <a href="#recognition"><b>Recognition</b></a> ·
  <a href="#contact"><b>Contact</b></a>
</p>

<p align="center">
  <a href="mailto:pandeyratneshwar1@gmail.com"><img src="https://img.shields.io/badge/Email-0A66C2?style=flat-square&logo=gmail&logoColor=white" alt="Email"/></a>
  <a href="https://www.linkedin.com/in/ratneshwar-pandey-a91bb5244"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <img src="https://img.shields.io/badge/open%20to-full--time%20roles-1F8A4C?style=flat-square" alt="Open to full-time roles"/>
  <img src="https://komarev.com/ghpvc/?username=RatneshwarPandey12220865&label=profile%20views&color=10161D&style=flat-square" alt="Profile views"/>
</p>

<br>

<a name="new"></a>
<img src="section-new.svg" width="100%" alt="Just shipped"/>

<p>
  <a href="https://github.com/RatneshwarPandey12220865/nba-copilot"><img src="card-nba.svg" width="49%" alt="B2B Next-Best-Action Copilot: 15 of 17 false claims blocked in testing"/></a>
  <a href="https://github.com/RatneshwarPandey12220865/campaign-analyst"><img src="card-campaign.svg" width="49%" alt="Campaign Analyst Agent: 80% correct against 34% for a no-LLM baseline"/></a>
</p>
<p>
  <a href="https://github.com/RatneshwarPandey12220865/dellivery-ndr-agent"><img src="card-ndr.svg" width="49%" alt="Dellivery NDR Rescue Agent: delivery rescue chat in 4 languages"/></a>
  <a href="https://github.com/RatneshwarPandey12220865/multi-source-power-bi-dashboard"><img src="card-pbimulti.svg" width="49%" alt="Multi-Source Power BI Dashboard with 9 data quality checks"/></a>
</p>
<p align="center">
  <a href="https://dellivery-ndr-agent-d9y3.onrender.com"><b>▶ Open the live NDR agent</b></a> (free hosting: the first visit can take about a minute) ·
  <a href="https://datastudio.google.com/reporting/2f18eb29-ee68-4526-8859-55d97bbb6968"><b>▶ Open the live Olist dashboard</b></a>
</p>

<details>
<summary>🔍 <b>How it works:</b> the copilot that fact-checks its own emails</summary>

```mermaid
flowchart LR
  A[Order history] --> B[ML ranks customers]
  B --> C[Code picks the card]
  C --> D[Retrieve product facts]
  D --> E[LLM drafts email]
  E --> F{Claim checker}
  F -- rejected, 1 retry --> E
  F -- supported --> H[Person approves or rejects]
```

</details>

<details>
<summary>🔍 <b>How it works:</b> the analyst whose LLM never calculates</summary>

```mermaid
flowchart LR
  Q[Question] --> P[LLM plans tool calls]
  P --> X[Code runs SQL, A/B test or targeting]
  X -- error, up to 2 repairs --> P
  X --> E[LLM explains the result]
  E --> C[Code checks every number]
  C --> A[Answer, limits and SQL]
  P -- not in the data --> N[Declines to answer]
```

</details>

<br>

<a name="projects"></a>
<img src="section-projects.svg" width="100%" alt="Projects by field"/>

<a name="ai"></a>
<details open>
<summary><b>🤖 AI agents &amp; RAG</b> · 9 projects</summary>
<br>

<p>
  <a href="https://github.com/RatneshwarPandey12220865/AISupplyChainDisruptionAgent"><img src="card-supplychain.svg" width="49%" alt="AI Supply Chain Disruption Agent"/></a>
  <a href="https://github.com/RatneshwarPandey12220865/ai-codebase-migration-agent"><img src="card-migration.svg" width="49%" alt="AI Codebase Migration Agent"/></a>
</p>
<p>
  <a href="https://github.com/RatneshwarPandey12220865/ai-clinical-operations-coordinator"><img src="card-clinical.svg" width="49%" alt="AI Clinical Operations Coordinator"/></a>
  <a href="https://github.com/RatneshwarPandey12220865/DocuMind-RAG-Project"><img src="card-documind.svg" width="49%" alt="DocuMind RAG"/></a>
</p>
<p>
  <a href="https://github.com/RatneshwarPandey12220865/deepflow"><img src="card-deepflow.svg" width="49%" alt="DeepFlow AI workflow builder"/></a>
  <a href="https://github.com/RatneshwarPandey12220865/Government-Gazette-Intelligence-Agent"><img src="card-gazette.svg" width="49%" alt="Government Gazette Intelligence Agent"/></a>
</p>
<p>
  <a href="https://github.com/RatneshwarPandey12220865/Hybrid-SLM-LLM-Router"><img src="card-router.svg" width="49%" alt="Hybrid SLM + LLM Router"/></a>
  <a href="https://github.com/RatneshwarPandey12220865/TaskPilot"><img src="card-taskpilot.svg" width="49%" alt="TaskPilot"/></a>
</p>
<p>
  <a href="https://github.com/RatneshwarPandey12220865/MultiAgentResearchAssistant"><img src="card-research.svg" width="49%" alt="Multi-Agent Research Assistant"/></a>
</p>

</details>

<a name="data"></a>
<details>
<summary><b>📊 Data, BI &amp; automation</b> · 6 projects</summary>
<br>

<p>
  <a href="https://github.com/RatneshwarPandey12220865/olist-delivery-experience-analysis"><img src="card-olist.svg" width="49%" alt="Late Deliveries and Reviews: 6.8% of orders, 32.5% of bad reviews"/></a>
  <a href="https://github.com/RatneshwarPandey12220865/cookie-cats-ab-test-decision"><img src="card-cookie.svg" width="49%" alt="Cookie Cats A/B test: do not ship"/></a>
</p>
<p>
  <a href="https://github.com/RatneshwarPandey12220865/automated-weekly-kpi-report"><img src="card-kpi.svg" width="49%" alt="Automated Weekly KPI Report"/></a>
  <a href="https://github.com/RatneshwarPandey12220865/excel-to-power-bi-migration"><img src="card-pbimigration.svg" width="49%" alt="Excel to Power BI Migration: 78 of 78 rows match"/></a>
</p>
<p>
  <a href="https://github.com/RatneshwarPandey12220865/automated-monthly-reporting-excel"><img src="card-monthly.svg" width="49%" alt="Automated Monthly Reporting in Excel"/></a>
  <a href="https://github.com/RatneshwarPandey12220865/Expense-Budget-Tracker-Automation"><img src="card-excel.svg" width="49%" alt="Expense and Budget Tracker: Excel dashboard with Python automation"/></a>
</p>

<details>
<summary>🔍 <b>How it works:</b> the weekly KPI pipeline that refuses bad data</summary>

```mermaid
flowchart LR
  I[Weekly CSVs] --> C[Clean]
  C --> K{Check}
  K -- bad week --> S[Nothing loaded, reason logged]
  K -- good --> D[(SQLite)]
  D --> Q[7 KPIs in SQL]
  Q --> R[HTML report, alerts, Excel history]
```

</details>

</details>

<a name="fintech"></a>
<details>
<summary><b>💳 Fintech</b> · 4 projects</summary>
<br>

<p>
  <a href="https://github.com/RatneshwarPandey12220865/CryptoPaymentGateway"><img src="card-crypto.svg" width="49%" alt="Crypto Payment Gateway in Rust, non-custodial"/></a>
  <a href="https://github.com/RatneshwarPandey12220865/fraudshield"><img src="card-fraud.svg" width="49%" alt="FraudShield: real-time fraud scoring"/></a>
</p>
<p>
  <a href="https://github.com/RatneshwarPandey12220865/payrecon"><img src="card-payrecon.svg" width="49%" alt="PayRecon: payment reconciliation"/></a>
  <a href="https://github.com/RatneshwarPandey12220865/creditwise"><img src="card-creditwise.svg" width="49%" alt="CreditWise: loan management and credit risk"/></a>
</p>

<details>
<summary>🔍 <b>How it works:</b> FraudShield, from transaction to analyst</summary>

```mermaid
flowchart LR
  T[Transaction] --> F[Features from 30-day history]
  F --> M[XGBoost score + SHAP]
  M -- low risk --> L[Stored]
  M -- medium or high --> A[Alert + case]
  A -- WebSocket --> H[Analyst decides]
  H --> Q[Live model-quality monitoring]
```

</details>

</details>

<a name="fullstack"></a>
<details>
<summary><b>🧱 Full-stack &amp; DevOps</b> · 5 projects</summary>
<br>

<p>
  <a href="https://github.com/RatneshwarPandey12220865/encore-ticket-booking"><img src="card-encore.svg" width="49%" alt="Encore: ticket booking that can't oversell"/></a>
  <a href="https://github.com/RatneshwarPandey12220865/EcommercePlatform"><img src="card-ecommerce.svg" width="49%" alt="E-Commerce Platform"/></a>
</p>
<p>
  <a href="https://github.com/RatneshwarPandey12220865/ProjectManagementWebsite"><img src="card-pm.svg" width="49%" alt="Project Management Platform"/></a>
</p>

| DevOps practice | What it does | Built with |
|---|---|---|
| [audit-ops](https://github.com/RatneshwarPandey12220865/audit-ops) | Audit-log API with the operations work around it: metrics, alerts, backup checks and an incident runbook you can test by breaking it | Docker, Prometheus, GitHub Actions |
| [infra-deploy](https://github.com/RatneshwarPandey12220865/infra-deploy) | Dev and prod environments as code, with release, rollback and drift detection, on local Docker | Terraform, Docker |

</details>

<details>
<summary><b>➕ More projects</b> · 11 more: AI tools, automation, full-stack apps and QA</summary>
<br>

| Project | What it does | Built with |
|---|---|---|
| [ResumeAnalyzer](https://github.com/RatneshwarPandey12220865/ResumeAnalyzer) | AI career coach: a six-step LangGraph pipeline extracts skills and finds gaps for 8 target roles via RAG | LangGraph, ChromaDB, DeepSeek, FastAPI, React |
| [AI-powered-Quality-Management-System](https://github.com/RatneshwarPandey12220865/AI-powered-Quality-Management-System) | Manufacturing QMS with CAPA workflow and LLM-backed root-cause analysis plus ML anomaly detection | Spring Boot, React, PostgreSQL, Kafka |
| [Food-delivery-logistics-platform](https://github.com/RatneshwarPandey12220865/Food-delivery-logistics-platform) | Delivery platform with an order state machine, Redis GEO courier dispatch and live GPS over WebSockets | NestJS, Next.js, PostgreSQL, Redis, RabbitMQ |
| [GSTautomation](https://github.com/RatneshwarPandey12220865/GSTautomation) | Looks up GSTIN details on India's GST portal, solving the CAPTCHA with multi-engine OCR and a Whisper audio fallback; crash-safe batch Excel lookups | Python, Playwright, Streamlit, ddddocr, Whisper |
| [PrepSaaS](https://github.com/RatneshwarPandey12220865/PrepSaaS) | Placement prep: aptitude, coding and HR practice rounds, Gemini resume analysis, progress tracking | React, Express, MongoDB, Gemini |
| [SlotSwapper](https://github.com/RatneshwarPandey12220865/SlotSwapper) | Peer-to-peer time-slot swapping marketplace that updates both calendars on accept | React, Zustand, Node/Express, JWT |
| [RealTimeChatAPI](https://github.com/RatneshwarPandey12220865/RealTimeChatAPI) | Room-based WebSocket chat with online/offline presence | FastAPI, WebSockets, React |
| [DilligentExpenseTrackerAssignment](https://github.com/RatneshwarPandey12220865/DilligentExpenseTrackerAssignment) | Expense API with filters, pagination, category/monthly totals and CSV export | FastAPI, Next.js, Pytest, Docker |
| [Platinumrx](https://github.com/RatneshwarPandey12220865/Platinumrx) | 32-test QA suite for an e-commerce app: UI flows + REST APIs, cross-browser, CI | Playwright, TypeScript, GitHub Actions |
| [LegalCasesProject](https://github.com/RatneshwarPandey12220865/LegalCasesProject) | Case and hearing management portal with notes, documents and a dashboard | Django REST, React |
| [HealthWebsite](https://github.com/RatneshwarPandey12220865/HealthWebsite) | Doctor appointment booking with patient, doctor and admin roles | React, Express, MongoDB, JWT |

</details>

<br>

<a name="guess"></a>
<img src="section-guess.svg" width="100%" alt="Guess the result"/>

<details>
<summary><b>1.</b> A mobile game wants to move its first gate from level 30 to level 40. Ship it?</summary>

> **No.** Day-7 retention fell from 19.02% to 18.20% (p = 0.002) across 90,189 players. [Read the decision memo](https://github.com/RatneshwarPandey12220865/cookie-cats-ab-test-decision/blob/HEAD/MEMO.md)

</details>
<details>
<summary><b>2.</b> 6.8% of orders arrive late. What share of the 1-2 star reviews do they receive: 7%, 15% or 33%?</summary>

> **About 33%.** Late orders receive 32.5% of all 1-2 star reviews, and in 70% of those cases the customer was still waiting when they wrote it. It is a strong link, not proof of cause. [See the analysis](https://github.com/RatneshwarPandey12220865/olist-delivery-experience-analysis)

</details>
<details>
<summary><b>3.</b> 30 people click "book" at the same moment. 5 seats are left. How many bookings?</summary>

> **Exactly 5.** One conditional <code>UPDATE</code> reserves the seat, and the tests force the race. [See the code](https://github.com/RatneshwarPandey12220865/encore-ticket-booking)

</details>
<details>
<summary><b>4.</b> Two emails, 64,000 customers. Does an ML model that picks the email per customer beat sending everyone the better one?</summary>

> **No.** Both reach an 18.1% visit rate, so the simple option wins. [See the experiment](https://github.com/RatneshwarPandey12220865/campaign-analyst#whom-should-we-target)

</details>

<br>

<a name="stack"></a>
<img src="section-stack.svg" width="100%" alt="Stack"/>
<img src="stack.svg" width="100%" alt="Tools counted across my 20 most recently updated public repos. AI and ML: scikit-learn, LangGraph, OpenAI SDK, LangChain, HF Transformers, XGBoost, SHAP. Backend: FastAPI, SQLAlchemy, Alembic, Celery, Rust with Axum. Frontend: React, TypeScript, Tailwind CSS, Recharts, Streamlit, Next.js. Data and BI: pandas, PostgreSQL, Excel, Redis, SciPy, Power BI, DuckDB. Ship and test: Pytest, GitHub Actions, Docker, Prometheus, Playwright, Terraform."/>

<br><br>

<a name="experience"></a>
<img src="section-experience.svg" width="100%" alt="Experience"/>
<img src="experience.svg" width="100%" alt="Now: looking for a full-time role. Jan–Jul 2026: Software Engineer Intern at KPMG — React + FastAPI apps, Playwright automation, web-scraping pipelines. Sep 2022–Jul 2026: B.Tech CSE, Lovely Professional University, CGPA 7.98/10."/>

<br><br>

<a name="recognition"></a>
<img src="section-recognition.svg" width="100%" alt="Recognition"/>
<img src="recognition.svg" width="100%" alt="1st place, Infineon Hackathon. 700+ competitive programming problems solved. 2024 certifications: NPTEL Cloud Computing (IIT Kharagpur), Prompt Engineering for LLMs, Supervised ML, Generative AI for Everyone."/>

<br><br>

<img src="section-stats.svg" width="100%" alt="Activity"/>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api?username=RatneshwarPandey12220865&show_icons=true&count_private=true&rank_icon=github&border_radius=14&bg_color=131A22&border_color=26323F&title_color=58A2EE&text_color=8E9BAA&icon_color=F2B84B&ring_color=58A2EE">
    <img src="https://github-readme-stats.vercel.app/api?username=RatneshwarPandey12220865&show_icons=true&count_private=true&rank_icon=github&border_radius=14&bg_color=FFFFFF&border_color=D3DAE3&title_color=0A66C2&text_color=566271&icon_color=C98A0B&ring_color=0A66C2" height="170" alt="GitHub stats"/>
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com/?user=RatneshwarPandey12220865&border_radius=14&background=131A22&stroke=26323F&border=26323F&ring=58A2EE&fire=F2B84B&currStreakNum=E4EAF0&sideNums=E4EAF0&currStreakLabel=58A2EE&sideLabels=8E9BAA&dates=8E9BAA">
    <img src="https://streak-stats.demolab.com/?user=RatneshwarPandey12220865&border_radius=14&background=FFFFFF&stroke=D3DAE3&border=D3DAE3&ring=0A66C2&fire=C98A0B&currStreakNum=10161D&sideNums=10161D&currStreakLabel=0A66C2&sideLabels=566271&dates=566271" height="170" alt="GitHub streak"/>
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-activity-graph.vercel.app/graph?username=RatneshwarPandey12220865&bg_color=131A22&color=8E9BAA&title_color=E4EAF0&line=58A2EE&point=F2B84B&area=true&area_color=58A2EE&hide_border=true&radius=14">
    <img src="https://github-readme-activity-graph.vercel.app/graph?username=RatneshwarPandey12220865&bg_color=FFFFFF&color=566271&title_color=10161D&line=0A66C2&point=C98A0B&area=true&area_color=0A66C2&hide_border=true&radius=14" width="100%" alt="Contribution activity graph"/>
  </picture>
</p>

<!-- Contribution snake, regenerated daily by .github/workflows/snake.yml -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RatneshwarPandey12220865/RatneshwarPandey12220865/output/github-contribution-grid-snake-dark.svg">
    <img src="https://raw.githubusercontent.com/RatneshwarPandey12220865/RatneshwarPandey12220865/output/github-contribution-grid-snake.svg" width="100%" alt="Contribution snake"/>
  </picture>
</p>

<br>

<a name="contact"></a>
<a href="mailto:pandeyratneshwar1@gmail.com?subject=Role%20opportunity"><img src="contact.svg" width="100%" alt="Hiring for AI, data, full-stack or cloud? Email pandeyratneshwar1@gmail.com"/></a>

<p align="center">
  <a href="https://ratneshwarpandey12220865.github.io/">Interactive portfolio</a> ·
  <a href="https://www.linkedin.com/in/ratneshwar-pandey-a91bb5244">LinkedIn</a> ·
  <a href="#top">Back to top ↑</a>
</p>
