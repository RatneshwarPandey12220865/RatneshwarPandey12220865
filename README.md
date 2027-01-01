<a name="top"></a>

<p align="center"><a href="https://ratneshwarpandey12220865.github.io/"><picture><source media="(max-width: 700px)" srcset="assets/hero-m.svg"><img src="assets/hero.svg" width="826" align="top" alt="Ratneshwar Pandey, AI/ML and full-stack engineer. I ship AI systems that show their work: agents with guardrails, RAG with citations, apps that can’t oversell. Open to full-time roles."></picture></a></p>

<p align="center">
  <a href="https://ratneshwarpandey12220865.github.io/"><img src="assets/btn-site.svg" height="38" alt="Open the interactive portfolio"></a>
  <a href="#new"><img src="assets/btn-new.svg" height="38" alt="Just shipped"></a>
  <a href="#featured"><img src="assets/btn-featured.svg" height="38" alt="Featured"></a>
  <a href="#projects"><img src="assets/btn-projects.svg" height="38" alt="All 56 projects"></a>
  <a href="#stack"><img src="assets/btn-stack.svg" height="38" alt="Stack"></a>
  <a href="#experience"><img src="assets/btn-experience.svg" height="38" alt="Experience"></a>
  <a href="#contact"><img src="assets/btn-contact.svg" height="38" alt="Contact"></a>
</p>

<a name="new"></a>

<p align="center"><picture><source media="(max-width: 700px)" srcset="assets/head-new-m.svg"><img src="assets/head-new.svg" width="826" align="top" alt="Four AI agents that stop and ask first. They read, look up and prepare the work. A person decides before anything is sent, booked or changed."></picture><a href="https://github.com/RatneshwarPandey12220865/switchyard-integration-agent"><picture><source media="(max-width: 700px)" srcset="assets/card-switchyard-integration-agent-m.svg"><img src="assets/card-switchyard-integration-agent.svg" width="826" align="top" alt="Switchyard: Integration Agent: 4 systems behind one question; every write needs an approved proposal"></picture></a><a href="https://github.com/RatneshwarPandey12220865/marginalia-knowledge-agent"><picture><source media="(max-width: 700px)" srcset="assets/card-marginalia-knowledge-agent-m.svg"><img src="assets/card-marginalia-knowledge-agent.svg" width="413" align="top" alt="Marginalia: Cited Answers: 0 leaks in 348 runs: every test question, asked as six different people"></picture></a><a href="https://github.com/RatneshwarPandey12220865/millwright-field-service-ai"><picture><source media="(max-width: 700px)" srcset="assets/card-millwright-field-service-ai-m.svg"><img src="assets/card-millwright-field-service-ai.svg" width="413" align="top" alt="Millwright: Predictive Maintenance: 14.7 h median head start on the alarm limit, across 52 simulated faults"></picture></a><a href="https://github.com/RatneshwarPandey12220865/routeslip-ai-operations"><picture><source media="(max-width: 700px)" srcset="assets/card-routeslip-ai-operations-m.svg"><img src="assets/card-routeslip-ai-operations.svg" width="826" align="top" alt="Routeslip: Back-Office Automation: 6 workflows each a JSON definition; runs can pause for hours"></picture></a></p>

<details>
<summary>🔍 <b>How it works:</b> Switchyard, one question across four systems</summary>

```mermaid
flowchart LR
  Q[Question or signed ERP event] --> A[LangGraph agent]
  A -- reads --> T[MCP tool server]
  T --> S[CRM, ERP, mail, chat]
  A -- proposes a write --> H{Person approves?}
  H -- no --> N[Nothing is sent]
  H -- yes, exactly these arguments --> T
```

</details>

<details>
<summary>🔍 <b>How it works:</b> Marginalia, access checked before the search</summary>

```mermaid
flowchart LR
  P[Person asks] --> R{May this person read it?}
  R --> K[Keyword search]
  R --> V[Vector search]
  K --> M[Merge and rerank]
  V --> M
  M --> A[LangGraph agent]
  A --> C{Does every citation exist?}
  C -- no, one retry --> A
  C -- yes --> O[Answer with its sources]
```

</details>

<br>

<p align="center"><picture><source media="(max-width: 700px)" srcset="assets/head-testing-m.svg"><img src="assets/head-testing.svg" width="826" align="top" alt="Four tools that catch bugs before users do. Small Python tools with one job each. All run from one command, in CI or in Docker."></picture><a href="https://github.com/RatneshwarPandey12220865/faultline"><picture><source media="(max-width: 700px)" srcset="assets/card-faultline-m.svg"><img src="assets/card-faultline.svg" width="413" align="top" alt="Faultline: Chaos Testing: 60 × 3 orders charged 3 times by ordinary retry code; none by the resilient version"></picture></a><a href="https://github.com/RatneshwarPandey12220865/driftguard"><picture><source media="(max-width: 700px)" srcset="assets/card-driftguard-m.svg"><img src="assets/card-driftguard.svg" width="413" align="top" alt="DriftGuard: API Contracts: 33 rules that know which direction the data flows"></picture></a><a href="https://github.com/RatneshwarPandey12220865/rewind"><picture><source media="(max-width: 700px)" srcset="assets/card-rewind-m.svg"><img src="assets/card-rewind.svg" width="413" align="top" alt="Rewind: Failure to Test: 68 → 7 values left after cutting four failing requests down to what matters"></picture></a><a href="https://github.com/RatneshwarPandey12220865/flakelens"><picture><source media="(max-width: 700px)" srcset="assets/card-flakelens-m.svg"><img src="assets/card-flakelens.svg" width="413" align="top" alt="FlakeLens: Flaky Test Finder: 8 / 8 planted causes diagnosed, with no healthy test accused"></picture></a></p>

<p align="center"><picture><source media="(max-width: 700px)" srcset="assets/head-data-m.svg"><img src="assets/head-data.svg" width="826" align="top" alt="Four pipelines that prove their numbers. Streaming, change data capture, ELT and search indexing, each measured and open about what broke."></picture><a href="https://github.com/RatneshwarPandey12220865/wikipedia-streaming"><picture><source media="(max-width: 700px)" srcset="assets/card-wikipedia-streaming-m.svg"><img src="assets/card-wikipedia-streaming.svg" width="413" align="top" alt="Live Wikipedia Edits: 60,007 edits in 30 minutes, 0 lost and 0 double counted, with four crashes along the way"></picture></a><a href="https://github.com/RatneshwarPandey12220865/cdc-lakehouse"><picture><source media="(max-width: 700px)" srcset="assets/card-cdc-lakehouse-m.svg"><img src="assets/card-cdc-lakehouse.svg" width="413" align="top" alt="CDC Lakehouse: 0 missing rows after 1,600 changes; revenue matches the source exactly"></picture></a><a href="https://github.com/RatneshwarPandey12220865/city-air-quality-elt"><picture><source media="(max-width: 700px)" srcset="assets/card-city-air-quality-elt-m.svg"><img src="assets/card-city-air-quality-elt.svg" width="413" align="top" alt="City Air Quality ELT: 131,400 hourly rows; in winds of 20 km/h or more, PM2.5 sits 44% below normal"></picture></a><a href="https://github.com/RatneshwarPandey12220865/docs-search-pipeline"><picture><source media="(max-width: 700px)" srcset="assets/card-docs-search-pipeline-m.svg"><img src="assets/card-docs-search-pipeline.svg" width="413" align="top" alt="Documentation Search Index: 10% → 53% right passage first: keyword search → vector search with reranking"></picture></a></p>

<details>
<summary>🔍 <b>How it works:</b> counting live Wikipedia edits exactly once</summary>

```mermaid
flowchart LR
  W[Wikimedia stream] --> P[Producer validates]
  P -- good --> K[(Kafka, 4 partitions)]
  P -- bad --> D[(Dead-letter topic)]
  K --> S[Spark removes repeats, counts per minute]
  S -- totals, safe to rewrite --> G[(Postgres)]
  G --> F[Grafana]
  K -. recount .-> X{Same totals?}
  G -.-> X
```

</details>

<details>
<summary>🗓️ <b>Also in December:</b> six more AI products</summary>
<br>

<p align="center"><a href="https://github.com/RatneshwarPandey12220865/nba-copilot"><picture><source media="(max-width: 700px)" srcset="assets/card-nba-copilot-m.svg"><img src="assets/card-nba-copilot.svg" width="413" align="top" alt="B2B Next-Best-Action Copilot: 15 / 17 false claims blocked in testing (rules alone: 5 of 17)"></picture></a><a href="https://github.com/RatneshwarPandey12220865/campaign-analyst"><picture><source media="(max-width: 700px)" srcset="assets/card-campaign-analyst-m.svg"><img src="assets/card-campaign-analyst.svg" width="413" align="top" alt="Campaign Analyst Agent: 80% vs 34% agent vs a no-LLM baseline on 50 new questions"></picture></a><a href="https://github.com/RatneshwarPandey12220865/dellivery-ndr-agent"><picture><source media="(max-width: 700px)" srcset="assets/card-dellivery-ndr-agent-m.svg"><img src="assets/card-dellivery-ndr-agent.svg" width="413" align="top" alt="Dellivery NDR Rescue Agent: 4 languages: English, Hinglish, Hindi and Tamil"></picture></a><a href="https://github.com/RatneshwarPandey12220865/pagerpilot"><picture><source media="(max-width: 700px)" srcset="assets/card-pagerpilot-m.svg"><img src="assets/card-pagerpilot.svg" width="413" align="top" alt="PagerPilot: AI On-Call Engineer: 7 / 11 MCP tools the investigating agent can see: only the read-only ones"></picture></a><a href="https://github.com/RatneshwarPandey12220865/vaani"><picture><source media="(max-width: 700px)" srcset="assets/card-vaani-m.svg"><img src="assets/card-vaani.svg" width="413" align="top" alt="Vaani: Multilingual Voice Agents: 3 languages it follows the caller between, mid-call"></picture></a><a href="https://github.com/RatneshwarPandey12220865/appforge"><picture><source media="(max-width: 700px)" srcset="assets/card-appforge-m.svg"><img src="assets/card-appforge.svg" width="413" align="top" alt="AppForge: Prompt-to-App Builder: 7 agent tools, with type and runtime errors fed back until the build is clean"></picture></a></p>

<p align="center">
  <a href="https://dellivery-ndr-agent-d9y3.onrender.com"><b>▶ Open the live NDR agent</b></a> (free hosting: the first visit can take about a minute)
</p>

</details>

<br>

<a name="featured"></a>

<p align="center"><picture><source media="(max-width: 700px)" srcset="assets/head-featured-m.svg"><img src="assets/head-featured.svg" width="826" align="top" alt="Start here: nine projects, nine results I can defend."></picture><a href="https://github.com/RatneshwarPandey12220865/olist-delivery-experience-analysis"><picture><source media="(max-width: 700px)" srcset="assets/card-olist-delivery-experience-analysis-m.svg"><img src="assets/card-olist-delivery-experience-analysis.svg" width="826" align="top" alt="Late Deliveries &amp; Reviews: 6.8% → 32.5% share of orders that are late → share of 1-2 star reviews"></picture></a><a href="https://github.com/RatneshwarPandey12220865/CryptoPaymentGateway"><picture><source media="(max-width: 700px)" srcset="assets/card-CryptoPaymentGateway-m.svg"><img src="assets/card-CryptoPaymentGateway.svg" width="413" align="top" alt="Crypto Payment Gateway: 0 keys held so the server can&#x27;t move merchant funds"></picture></a><a href="https://github.com/RatneshwarPandey12220865/cookie-cats-ab-test-decision"><picture><source media="(max-width: 700px)" srcset="assets/card-cookie-cats-ab-test-decision-m.svg"><img src="assets/card-cookie-cats-ab-test-decision.svg" width="413" align="top" alt="Cookie Cats Launch Decision: Don&#x27;t ship day-7 retention fell 0.82 points (p = 0.002)"></picture></a><a href="https://github.com/RatneshwarPandey12220865/encore-ticket-booking"><picture><source media="(max-width: 700px)" srcset="assets/card-encore-ticket-booking-m.svg"><img src="assets/card-encore-ticket-booking.svg" width="413" align="top" alt="Encore: Ticket Booking: 30 → 5 simultaneous requests for 5 seats → exactly 5 bookings"></picture></a><a href="https://github.com/RatneshwarPandey12220865/AISupplyChainDisruptionAgent"><picture><source media="(max-width: 700px)" srcset="assets/card-AISupplyChainDisruptionAgent-m.svg"><img src="assets/card-AISupplyChainDisruptionAgent.svg" width="413" align="top" alt="Supply Chain Disruption Agent: 10k Monte Carlo runs per disruption; fail-closed guardrails decide auto vs human"></picture></a><a href="https://github.com/RatneshwarPandey12220865/DocuMind-RAG-Project"><picture><source media="(max-width: 700px)" srcset="assets/card-DocuMind-RAG-Project-m.svg"><img src="assets/card-DocuMind-RAG-Project.svg" width="413" align="top" alt="DocuMind RAG: 0.888 MRR with hybrid search + rerank (dense only: 0.852)"></picture></a><a href="https://github.com/RatneshwarPandey12220865/fraudshield"><picture><source media="(max-width: 700px)" srcset="assets/card-fraudshield-m.svg"><img src="assets/card-fraudshield.svg" width="413" align="top" alt="FraudShield: 0.78 recall at a 0.4% false-positive rate, on synthetic test data"></picture></a><a href="https://github.com/RatneshwarPandey12220865/ai-codebase-migration-agent"><picture><source media="(max-width: 700px)" srcset="assets/card-ai-codebase-migration-agent-m.svg"><img src="assets/card-ai-codebase-migration-agent.svg" width="413" align="top" alt="Codebase Migration Agent: 0 keys needed for the dry-run preview: see the diff before any LLM call"></picture></a><a href="https://github.com/RatneshwarPandey12220865/ai-clinical-operations-coordinator"><picture><source media="(max-width: 700px)" srcset="assets/card-ai-clinical-operations-coordinator-m.svg"><img src="assets/card-ai-clinical-operations-coordinator.svg" width="413" align="top" alt="Clinical Operations Coordinator: 3 local Hugging Face models: no patient data leaves the machine"></picture></a></p>

<p align="center">
  <a href="https://datastudio.google.com/reporting/2f18eb29-ee68-4526-8859-55d97bbb6968"><b>▶ Open the live Olist dashboard</b></a>
</p>

<a name="projects"></a>

<p align="center"><picture><source media="(max-width: 700px)" srcset="assets/head-projects-m.svg"><img src="assets/head-projects.svg" width="826" align="top" alt="All 56 projects, by field. Open a field below. On the portfolio you can search and filter them."></picture></p>

<details>
<summary>🤖 <b>AI agents, RAG & ML</b> · 23</summary>
<br>

| Project | What it does | Result | Built with |
|---|---|---|---|
| [Switchyard: Integration Agent](https://github.com/RatneshwarPandey12220865/switchyard-integration-agent) | Ask in one sentence and it works across a company's CRM, ERP, mail and chat, then drafts the emails and waits. Nothing is sent until a person approves it. The connected systems are simulated. | **4 systems** behind one question; every write needs an approved proposal | LangGraph, MCP, FastAPI, Next.js, PostgreSQL |
| [Marginalia: Cited Answers](https://github.com/RatneshwarPandey12220865/marginalia-knowledge-agent) | Answers from a company's own documents, shows the sentence behind every statement, and prepares the paperwork that follows. | **0 leaks** in 348 runs: every test question, asked as six different people | LangGraph, pgvector, BM25, Reranking, ONNX |
| [Millwright: Predictive Maintenance](https://github.com/RatneshwarPandey12220865/millwright-field-service-ai) | Learns how each machine behaves at its current load, notices drift before the alarm limit, finds the cause in the manual, plans the repair, and closes the job only when the sensors agree. | **14.7 h** median head start on the alarm limit, across 52 simulated faults | LangGraph, NumPy, FastAPI, Next.js, PostgreSQL |
| [Routeslip: Back-Office Automation](https://github.com/RatneshwarPandey12220865/routeslip-ai-operations) | Six back-office workflows, from invoices to onboarding. Agents read, look up and draft; people decide on anything that books money, changes a record or sends an email. | **6 workflows** each a JSON definition; runs can pause for hours | LangGraph, Celery, FastAPI, Next.js, PostgreSQL |
| [B2B Next-Best-Action Copilot](https://github.com/RatneshwarPandey12220865/nba-copilot) | Ranks business customers, picks which card to pitch and drafts the email. A checker blocks unsupported claims, and a person approves every email. | **15 / 17** false claims blocked in testing (rules alone: 5 of 17) | LangGraph, Qwen2.5 3B, scikit-learn, NLI, Embeddings |
| [Dellivery NDR Rescue Agent](https://github.com/RatneshwarPandey12220865/dellivery-ndr-agent) · [live ↗](https://dellivery-ndr-agent-d9y3.onrender.com) | Chats with customers after a failed cash-on-delivery attempt, books a new slot, fixes the address or switches to prepaid, and writes the outcome back to the delivery system. | **4** languages: English, Hinglish, Hindi and Tamil | FastAPI, DeepSeek, PostgreSQL, SQLite, pytest |
| [PagerPilot: AI On-Call Engineer](https://github.com/RatneshwarPandey12220865/pagerpilot) | Alerts in, postmortem out. Claude investigates incidents through read-only MCP tools, proposes a fix, waits for approval, runs it and checks the recovery. | **7 / 11** MCP tools the investigating agent can see: only the read-only ones | Claude, MCP, Temporal, Fastify, Next.js |
| [Vaani: Multilingual Voice Agents](https://github.com/RatneshwarPandey12220865/vaani) | AI phone agents that answer a business's number in Hindi, English or Hinglish: answer from its price list and FAQs, book into Google Calendar, confirm on WhatsApp and hand over to staff. | **3** languages it follows the caller between, mid-call | Claude, Twilio, Deepgram, ElevenLabs, Sarvam |
| [AppForge: Prompt-to-App Builder](https://github.com/RatneshwarPandey12220865/appforge) | Describe an app, get a running React app with a live preview link. | **7** agent tools, with type and runtime errors fed back until the build is clean | Claude, Next.js, Fastify, BullMQ, Docker |
| [Supply Chain Disruption Agent](https://github.com/RatneshwarPandey12220865/AISupplyChainDisruptionAgent) | Seven-agent LangGraph pipeline that detects a disruption, prices the risk, simulates every mitigation, auto-executes safe plans and pauses risky ones for a planner, durably. | **10k** Monte Carlo runs per disruption; fail-closed guardrails decide auto vs human | LangGraph, DeepSeek, FastAPI, Next.js, TimescaleDB |
| [DocuMind RAG](https://github.com/RatneshwarPandey12220865/DocuMind-RAG-Project) | Chat with your PDFs and get answers with clickable page citations. | **0.888** MRR with hybrid search + rerank (dense only: 0.852) | Qdrant, FastAPI, Next.js, Ollama, DeepSeek |
| [Codebase Migration Agent](https://github.com/RatneshwarPandey12220865/ai-codebase-migration-agent) | Migrates Python 2 → 3 and CommonJS → ESM one dependency layer at a time: Tree-Sitter graph, codemods first, DeepSeek for judgement calls, Docker-sandboxed tests, a self-healing loop and stacked PRs. | **0 keys** needed for the dry-run preview: see the diff before any LLM call | LangGraph, Tree-sitter, LibCST, Docker, DeepSeek |
| [Clinical Operations Coordinator](https://github.com/RatneshwarPandey12220865/ai-clinical-operations-coordinator) | Non-diagnostic hospital-admin assistant: identifiers masked before any LLM call (and the call blocked if one slips through), clinician approval queue, RBAC, hash-chained audit, FHIR R4 + HL7 v2. | **3** local Hugging Face models: no patient data leaves the machine | FastAPI, Hugging Face, Claude, Ollama, FHIR |
| [DeepFlow](https://github.com/RatneshwarPandey12220865/deepflow) | AI-native n8n-style builder: drag LLM, tool-using agent, RAG and human-approval nodes onto a canvas, or describe the workflow in English and let Copilot draft a validated graph. | **9** node types, one queue job each, cycles rejected at save time | Next.js, React Flow, Express, BullMQ, pgvector |
| [AI-powered-Quality-Management-System](https://github.com/RatneshwarPandey12220865/AI-powered-Quality-Management-System) | Manufacturing QMS: batches, inspections, defects, CAPA workflow, plus Claude/DeepSeek-backed root-cause analysis with ML anomaly detection. |  | Spring Boot, React, PostgreSQL, Kafka, Python |
| [ProjectManagementWebsite](https://github.com/RatneshwarPandey12220865/ProjectManagementWebsite) | AI-powered project management platform (Jira/Notion-style): Next.js + GraphQL kanban boards, real-time notifications, role-based team workspaces. |  | Next.js, GraphQL, FastAPI, PostgreSQL, Redis |
| [MultiAgentResearchAssistant](https://github.com/RatneshwarPandey12220865/MultiAgentResearchAssistant) | Four LangGraph agents (researcher, summarizer, fact-checker, report writer) behind FastAPI, streaming progress to a React dashboard over SSE. | **~60%** less manual research time | LangGraph, FastAPI, React, PostgreSQL, Celery |
| [ResumeAnalyzer](https://github.com/RatneshwarPandey12220865/ResumeAnalyzer) | AI resume analyzer and career coach: a 6-step LangGraph pipeline extracts skills, finds gaps for 8 target roles via RAG over ChromaDB. |  | LangGraph, RAG, ChromaDB, FastAPI, React/TS |
| [Hybrid-SLM-LLM-Router](https://github.com/RatneshwarPandey12220865/Hybrid-SLM-LLM-Router) | Answers most queries with a local 3B model (Ollama), escalating only low-confidence ones to a large model (Groq) — with a cost/accuracy ledger. | **3B → 120B** escalate only on low confidence | Ollama, Groq, Python |
| [TaskPilot](https://github.com/RatneshwarPandey12220865/TaskPilot) | Autonomous LangGraph agent that plans, acts, and pauses for human approval before risky steps, with dry-run previews and an audit trail. |  | LangGraph, MCP, SQLite |
| [Government-Gazette-Intelligence-Agent](https://github.com/RatneshwarPandey12220865/Government-Gazette-Intelligence-Agent) | Multi-agent system that scrapes, OCRs and extracts Indian state/national gazettes, then answers questions with verified citations. | **7 + 1** specialist agents + supervisor | FastAPI, DeepSeek, Tesseract OCR, Hindi+English |
| [GSTautomation](https://github.com/RatneshwarPandey12220865/GSTautomation) | Streamlit app that looks up GSTIN details on India's GST portal, auto-solving CAPTCHAs with multi-engine OCR and a Whisper audio fallback. |  | Streamlit, OCR, Whisper, Excel batch |
| [healtheaseweebsiter](https://github.com/RatneshwarPandey12220865/healtheaseweebsiter) | Health portal with Passport login, a GPT-powered medical-query assistant, appointment booking and Socket.io chat rooms. |  | Express, EJS, Passport, GPT, Socket.io |

</details>

<details>
<summary>🧱 <b>Full-stack, backend & automation</b> · 10</summary>
<br>

| Project | What it does | Result | Built with |
|---|---|---|---|
| [Encore: Ticket Booking](https://github.com/RatneshwarPandey12220865/encore-ticket-booking) | Event ticket booking that can't oversell: seats are reserved with one conditional UPDATE, races are forced in tests, and every rule was written test-first (134 backend tests, 100% coverage on PostgreSQL). | **30 → 5** simultaneous requests for 5 seats → exactly 5 bookings | FastAPI, PostgreSQL, Supabase, React 19, TypeScript |
| [Feature-Flag-System](https://github.com/RatneshwarPandey12220865/Feature-Flag-System) | Feature flag service for toggling functionality safely, without redeploying. |  | TypeScript, Node.js |
| [Food-delivery-logistics-platform](https://github.com/RatneshwarPandey12220865/Food-delivery-logistics-platform) | Swiggy/Uber-Eats-style delivery platform: real order state machine, Redis GEO courier dispatch, live GPS over WebSockets, async event bus. |  | NestJS, Next.js, PostgreSQL, Redis, RabbitMQ |
| [EcommercePlatform](https://github.com/RatneshwarPandey12220865/EcommercePlatform) | Spring Boot microservices e-commerce platform: API gateway plus auth, product, order, payment and notification services, a Next.js storefront. | **320 → 45 ms** catalog query time | Spring Boot, Next.js, Docker Compose, Microservices, CI |
| [RealTimeChatAPI](https://github.com/RatneshwarPandey12220865/RealTimeChatAPI) | Room-based real-time chat on WebSockets with live online/offline presence tracking. |  | FastAPI, WebSockets, React, Vite |
| [DilligentExpenseTrackerAssignment](https://github.com/RatneshwarPandey12220865/DilligentExpenseTrackerAssignment) | Expense tracker API with filtering, search, pagination, category totals, monthly summaries and CSV export. |  | FastAPI, Next.js, pytest, Docker |
| [GSTCalculation](https://github.com/RatneshwarPandey12220865/GSTCalculation) | Earlier single-file version of the GST lookup tool: Playwright + ddddocr CAPTCHA solving in Streamlit. |  | Playwright, ddddocr, Streamlit |
| [LegalCasesProject](https://github.com/RatneshwarPandey12220865/LegalCasesProject) | Case and hearing management portal with case CRUD, hearing scheduling, notes, documents and a dashboard. |  | Django REST, React |
| [HealthWebsite](https://github.com/RatneshwarPandey12220865/HealthWebsite) | Doctor appointment booking system with patient, doctor and admin roles, plus a doctor-approval workflow. |  | React, Tailwind, Node/Express, MongoDB, JWT |
| [SlotSwapper](https://github.com/RatneshwarPandey12220865/SlotSwapper) | Peer-to-peer time-slot swapping app: mark slots swappable, browse a marketplace, send swap requests that update both calendars. |  | React 18, Zustand, Node/Express, JWT |

</details>

<details>
<summary>📊 <b>Data & BI</b> · 8</summary>
<br>

| Project | What it does | Result | Built with |
|---|---|---|---|
| [Campaign Analyst Agent](https://github.com/RatneshwarPandey12220865/campaign-analyst) | Ask a marketing question in plain English. The LLM plans and explains but never calculates: code does the maths, and every number in the reply is checked. | **80% vs 34%** agent vs a no-LLM baseline on 50 new questions | LangGraph, Qwen2.5 3B, DuckDB, scikit-learn, SciPy |
| [Multi-Source Power BI Dashboard](https://github.com/RatneshwarPandey12220865/multi-source-power-bi-dashboard) | PostgreSQL, CSV and Excel combined in one Power BI model of the Olist marketplace, with a page that checks for duplicates, missing values and totals that don't match. | **9 checks** on about 99,000 orders; 323 have payments that don't match | Power BI, DAX, PostgreSQL, SQL, Excel |
| [Excel to Power BI Migration](https://github.com/RatneshwarPandey12220865/excel-to-power-bi-migration) | A monthly sales report built in Excel, rebuilt in Power BI as a star schema, then reconciled by month, category and region. | **78 / 78** detail rows match; $109.8M total in both | Power BI, DAX, Excel, SUMIFS, Star schema |
| [Automated Monthly Reporting](https://github.com/RatneshwarPandey12220865/automated-monthly-reporting-excel) | One button combines a folder of messy monthly CSVs, cleans them, refreshes the pivot tables and charts, and exports a PDF. | **1 click** 12 files and 30,726 order lines into one PDF | Excel, Power Query, VBA, Pivot tables |
| [Late Deliveries & Reviews](https://github.com/RatneshwarPandey12220865/olist-delivery-experience-analysis) · [live ↗](https://datastudio.google.com/reporting/2f18eb29-ee68-4526-8859-55d97bbb6968) | How much do late deliveries hurt an online marketplace, and where should it act first? 96,470 orders analysed in SQL, with headline numbers re-checked in pandas and a live dashboard. | **6.8% → 32.5%** share of orders that are late → share of 1-2 star reviews | SQL, SQLite, pandas, PySpark, Looker Studio |
| [Automated Weekly KPI Report](https://github.com/RatneshwarPandey12220865/automated-weekly-kpi-report) | One command loads the week's files, cleans and checks them, calculates 7 KPIs and writes a report that says what is unusual. | **3 weeks early** flagged the 2018 delivery crisis before its peak, replaying real data | pandas, SQL, SQLite, Excel |
| [Cookie Cats Launch Decision](https://github.com/RatneshwarPandey12220865/cookie-cats-ab-test-decision) | Should a mobile game move its first gate from level 30 to level 40? 90,189 players, a split check that failed and was accounted for, and a one-page memo a manager can act on. | **Don't ship** day-7 retention fell 0.82 points (p = 0.002) | pandas, SciPy, matplotlib, Excel |
| [Expense & Budget Tracker (Excel)](https://github.com/RatneshwarPandey12220865/Expense-Budget-Tracker-Automation) | Bank and card statement CSVs in, a formula-driven Excel dashboard out. | **4,700 / 4,700** values Excel calculated that match an independent Python check | Excel, SUMIFS, INDEX/MATCH, Excel Tables, Conditional Formatting |

</details>

<details>
<summary>🧪 <b>Testing tools</b> · 5</summary>
<br>

| Project | What it does | Result | Built with |
|---|---|---|---|
| [Faultline: Chaos Testing](https://github.com/RatneshwarPandey12220865/faultline) | Breaks an application's dependencies on purpose and measures what survives, then checks that the data is still correct. | **60 × 3** orders charged 3 times by ordinary retry code; none by the resilient version | asyncio, TCP proxy, httpx, FastAPI, SQLite |
| [DriftGuard: API Contracts](https://github.com/RatneshwarPandey12220865/driftguard) | Detects breaking changes in an HTTP API before its consumers do. | **33 rules** that know which direction the data flows | JSON Schema, OpenAPI, FastAPI, SQLite, pytest |
| [Rewind: Failure to Test](https://github.com/RatneshwarPandey12220865/rewind) | Turns a production failure into a small pytest file that fails until the bug is fixed. | **68 → 7** values left after cutting four failing requests down to what matters | ASGI, Delta debugging, FastAPI, SQLite, pytest |
| [FlakeLens: Flaky Test Finder](https://github.com/RatneshwarPandey12220865/flakelens) | Finds flaky tests, proves why they are flaky, and prints a command that reproduces the failure. | **8 / 8** planted causes diagnosed, with no healthy test accused | pytest plugin, Fisher's exact test, Delta debugging, SQLite, Docker |
| [Platinumrx](https://github.com/RatneshwarPandey12220865/Platinumrx) | QA automation suite: 32 tests across login, products, cart, checkout and REST APIs, Page Object Model, cross-browser, CI. |  | Playwright, TypeScript, GitHub Actions |

</details>

<details>
<summary>🛰️ <b>Data engineering</b> · 4</summary>
<br>

| Project | What it does | Result | Built with |
|---|---|---|---|
| [Live Wikipedia Edits](https://github.com/RatneshwarPandey12220865/wikipedia-streaming) | Reads every public edit to Wikipedia and its sister sites, counts them per minute and shows them on a live dashboard, bots and people separately. | **60,007** edits in 30 minutes, 0 lost and 0 double counted, with four crashes along the way | Kafka, Spark, PostgreSQL, Grafana, Docker |
| [CDC Lakehouse](https://github.com/RatneshwarPandey12220865/cdc-lakehouse) | Keeps analytics tables in step with a changing store database without querying it. | **0 missing** rows after 1,600 changes; revenue matches the source exactly | Debezium, Kafka, Spark, Delta Lake, PostgreSQL |
| [City Air Quality ELT](https://github.com/RatneshwarPandey12220865/city-air-quality-elt) | Loads hourly weather and air quality for 15 cities every day, tests it, and models it to answer one question: which cities have the worst air, and how does the weather affect it? | **131,400** hourly rows; in winds of 20 km/h or more, PM2.5 sits 44% below normal | dbt, Airflow, PostgreSQL, BigQuery, Metabase |
| [Documentation Search Index](https://github.com/RatneshwarPandey12220865/docs-search-pipeline) | Keeps a searchable index of documentation in step with the files and measures how well it finds the right passage. | **10% → 53%** right passage first: keyword search → vector search with reranking | pgvector, PostgreSQL, Embeddings, Reranking, pytest |

</details>

<details>
<summary>💳 <b>Fintech</b> · 4</summary>
<br>

| Project | What it does | Result | Built with |
|---|---|---|---|
| [Crypto Payment Gateway](https://github.com/RatneshwarPandey12220865/CryptoPaymentGateway) | Non-custodial payment gateway: a fresh Bitcoin address per invoice, signed webhooks, and refunds as unsigned transactions the merchant signs in their own wallet. | **0 keys held** so the server can't move merchant funds | Rust, Axum, PostgreSQL, Redis, Bitcoin Core |
| [FraudShield](https://github.com/RatneshwarPandey12220865/fraudshield) | Scores transactions as they arrive and streams risky ones to analysts over WebSockets, each with a SHAP explanation. | **0.78 recall** at a 0.4% false-positive rate, on synthetic test data | FastAPI, XGBoost, SHAP, scikit-learn, React |
| [PayRecon](https://github.com/RatneshwarPandey12220865/payrecon) | Multi-tenant app that reconciles a company's ledger against bank and gateway files, explains every mismatch, and flags unusual transactions with an Isolation Forest. | **5 passes** from exact to fuzzy, each with a confidence score | FastAPI, pandas, RapidFuzz, scikit-learn, React |
| [CreditWise](https://github.com/RatneshwarPandey12220865/creditwise) | Loan platform with customer, officer and admin portals: eligibility rules, a default-risk model with SHAP explanations, EMI schedules and test-mode Razorpay payments. | **0.893** ROC AUC on held-out synthetic applicants | FastAPI, scikit-learn, SHAP, React, PostgreSQL |

</details>

<details>
<summary>⚙️ <b>DevOps</b> · 2</summary>
<br>

| Project | What it does | Result | Built with |
|---|---|---|---|
| [Audit Log Service](https://github.com/RatneshwarPandey12220865/audit-ops) | A small audit-event API with the operations work around it: health checks, Prometheus alerts, verified backups, and an incident runbook you can test by breaking it. |  | FastAPI, Prometheus, Docker, GitHub Actions, pytest |
| [Infrastructure as Code](https://github.com/RatneshwarPandey12220865/infra-deploy) | Dev and prod environments from one Terraform config on local Docker, with release, rollback and drift detection. |  | Terraform, Docker, GitHub Actions |

</details>

<details>
<summary>🔍 <b>More diagrams:</b> B2B copilot, campaign analyst, KPI pipeline, FraudShield</summary>

**The copilot that fact-checks its own emails**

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

**The analyst whose LLM never calculates**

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

**The weekly KPI pipeline that refuses bad data**

```mermaid
flowchart LR
  I[Weekly CSVs] --> C[Clean]
  C --> K{Check}
  K -- bad week --> S[Nothing loaded, reason logged]
  K -- good --> D[(SQLite)]
  D --> Q[7 KPIs in SQL]
  Q --> R[HTML report, alerts, Excel history]
```

**FraudShield, from transaction to analyst**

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

<br>

<a name="guess"></a>

<p align="center"><picture><source media="(max-width: 700px)" srcset="assets/head-guess-m.svg"><img src="assets/head-guess.svg" width="826" align="top" alt="Guess the result. Five real questions from my repos. Make a guess, then click to check."></picture></p>

<details>
<summary><b>1.</b> A payment goes through, but the reply is lost. The code does the sensible thing and retries. What happens?</summary>

> **Each of the 60 customers is charged three times, for orders that are never recorded.** The resilient version charges nobody twice. [See the experiment](https://github.com/RatneshwarPandey12220865/faultline)

</details>
<details>
<summary><b>2.</b> A mobile game wants to move its first gate from level 30 to level 40. Ship it?</summary>

> **No.** Day-7 retention fell from 19.02% to 18.20% (p = 0.002) across 90,189 players. [Read the decision memo](https://github.com/RatneshwarPandey12220865/cookie-cats-ab-test-decision/blob/HEAD/MEMO.md)

</details>
<details>
<summary><b>3.</b> 6.8% of orders arrive late. What share of the 1-2 star reviews do they receive: 7%, 15% or 33%?</summary>

> **About 33%.** Late orders receive 32.5% of all 1-2 star reviews, and in 70% of those cases the customer was still waiting when they wrote it. It is a strong link, not proof of cause. [See the analysis](https://github.com/RatneshwarPandey12220865/olist-delivery-experience-analysis)

</details>
<details>
<summary><b>4.</b> 30 people click "book" at the same moment. 5 seats are left. How many bookings?</summary>

> **Exactly 5.** One conditional <code>UPDATE</code> reserves the seat, and the tests force the race. [See the code](https://github.com/RatneshwarPandey12220865/encore-ticket-booking)

</details>
<details>
<summary><b>5.</b> Two emails, 64,000 customers. Does an ML model that picks the email per customer beat sending everyone the better one?</summary>

> **No.** Both reach an 18.1% visit rate, so the simple option wins. [See the experiment](https://github.com/RatneshwarPandey12220865/campaign-analyst#whom-should-we-target)

</details>

<br>

<a name="stack"></a>

<p align="center"><picture><source media="(max-width: 700px)" srcset="assets/head-stack-m.svg"><img src="assets/head-stack.svg" width="826" align="top" alt="Language footprint across those 56 projects."></picture><picture><source media="(max-width: 700px)" srcset="assets/stack-m.svg"><img src="assets/stack.svg" width="826" align="top" alt="Languages and tools, counted across all projects: Python 36, TypeScript 8, JavaScript 4, DAX 2, Java 2, VBA 1, HCL 1, Rust 1, EJS 1"></picture></p>

<a name="experience"></a>

<p align="center"><picture><source media="(max-width: 700px)" srcset="assets/head-experience-m.svg"><img src="assets/head-experience.svg" width="826" align="top" alt="Timeline."></picture><picture><source media="(max-width: 700px)" srcset="assets/timeline-m.svg"><img src="assets/timeline.svg" width="826" align="top" alt="Now: open to full-time roles. Jan to Jul 2026: Software Engineer Intern at KPMG. Sep 2022 to Jul 2026: B.Tech CSE, Lovely Professional University, CGPA 7.98/10."></picture></p>

<a name="recognition"></a>

<p align="center"><picture><source media="(max-width: 700px)" srcset="assets/head-recognition-m.svg"><img src="assets/head-recognition.svg" width="826" align="top" alt="Recognition &amp; proof points."></picture><picture><source media="(max-width: 700px)" srcset="assets/recognition-m.svg"><img src="assets/recognition.svg" width="826" align="top" alt="1st place, Infineon hackathon. 700+ competitive programming problems. NPTEL Cloud Computing, IIT Kharagpur, and three AI certifications."></picture></p>

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=RatneshwarPandey12220865&show_icons=true&rank_icon=github&border_radius=14&bg_color=15180F&border_color=33392A&title_color=FFB454&text_color=A8AC98&icon_color=7FE0C9&ring_color=FFB454" height="170" alt="GitHub stats"/>
  <img src="https://streak-stats.demolab.com/?user=RatneshwarPandey12220865&border_radius=14&background=15180F&stroke=33392A&border=33392A&ring=FFB454&fire=E0684F&currStreakNum=EEF0E4&sideNums=EEF0E4&currStreakLabel=FFB454&sideLabels=A8AC98&dates=7D826F" height="170" alt="GitHub streak"/>
</p>

<p align="center">
  <img src="https://github-readme-activity-graph.vercel.app/graph?username=RatneshwarPandey12220865&bg_color=0C0E0B&color=A8AC98&title_color=EEF0E4&line=FFB454&point=7FE0C9&area=true&area_color=FFB454&hide_border=true&radius=14" width="826" alt="Contribution activity graph"/>
</p>

<!-- Contribution snake, regenerated daily by .github/workflows/snake.yml -->
<p align="center">
  <img src="https://raw.githubusercontent.com/RatneshwarPandey12220865/RatneshwarPandey12220865/output/github-contribution-grid-snake-dark.svg" width="826" alt="Contribution snake"/>
</p>

<a name="contact"></a>

<p align="center"><a href="mailto:pandeyratneshwar1@gmail.com?subject=Role%20opportunity"><picture><source media="(max-width: 700px)" srcset="assets/contact-m.svg"><img src="assets/contact.svg" width="826" align="top" alt="Let’s build something that has to actually work. Email pandeyratneshwar1@gmail.com"></picture></a></p>

<p align="center">
  <a href="https://ratneshwarpandey12220865.github.io/"><img src="assets/btn-site2.svg" height="38" alt="Interactive portfolio"></a>
  <a href="https://www.linkedin.com/in/ratneshwar-pandey-a91bb5244"><img src="assets/btn-linkedin.svg" height="38" alt="LinkedIn"></a>
  <a href="#top"><img src="assets/btn-top.svg" height="38" alt="Back to top"></a>
</p>
