<a name="top"></a>

{{HERO}}
{{BUTTONS}}

<a name="new"></a>

{{AGENTS}}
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

{{TESTING}}
{{DATA}}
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

{{DECEMBER}}
<p align="center">
  <a href="https://dellivery-ndr-agent-d9y3.onrender.com"><b>▶ Open the live NDR agent</b></a> (free hosting: the first visit can take about a minute)
</p>

</details>

<br>

<a name="featured"></a>

{{FEATURED}}
<p align="center">
  <a href="https://datastudio.google.com/reporting/2f18eb29-ee68-4526-8859-55d97bbb6968"><b>▶ Open the live Olist dashboard</b></a>
</p>

<a name="projects"></a>

{{PROJECTS}}
{{FIELDS}}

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

{{GUESS}}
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

{{STACK}}
<a name="experience"></a>

{{EXPERIENCE}}
<a name="recognition"></a>

{{RECOGNITION}}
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

{{CONTACT}}
{{LINKS}}
