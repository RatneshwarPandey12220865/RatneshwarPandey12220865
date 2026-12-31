"""Generate the theme-aware SVG assets used by the profile README.

Every SVG carries its own light palette plus a prefers-color-scheme: dark
override, so one file matches both GitHub themes. Run:  python build_assets.py
"""
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parent  # the SVGs live next to README.md

DISPLAY = "'Bricolage Grotesque','Segoe UI Variable Display','Segoe UI','Helvetica Neue',Arial,sans-serif"
BODY = "'IBM Plex Sans','Segoe UI','Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono',ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

STYLE = f"""
<style>
.bg{{fill:#F2F4F7}} .sf{{fill:#FFFFFF}} .s2{{fill:#E8ECF1}} .ln{{stroke:#D3DAE3}} .lnf{{fill:#D3DAE3}}
.ink{{fill:#10161D}} .mu{{fill:#566271}} .ac{{fill:#0A66C2}} .acs{{fill:#DCEAF8}} .acst{{stroke:#0A66C2}}
.mk{{fill:#C98A0B}} .mks{{fill:#FCEFC9}} .mkst{{stroke:#C98A0B}} .ok{{fill:#1F8A4C}} .onac{{fill:#FFFFFF}}
.d{{font-family:{DISPLAY}}} .b{{font-family:{BODY}}} .m{{font-family:{MONO}}}
.flow{{stroke-dasharray:4 4;animation:flow .7s linear infinite}}
.pulse{{animation:pulse 2.4s ease-out infinite;transform-origin:center;transform-box:fill-box}}
.qa{{opacity:0;animation:qa 18s linear infinite}} .q2{{animation-delay:6s}} .q3{{animation-delay:12s}}
@keyframes qa{{0%{{opacity:0}}2%,31%{{opacity:1}}33.3%,100%{{opacity:0}}}}
@keyframes flow{{to{{stroke-dashoffset:-16}}}}
@keyframes pulse{{0%{{opacity:.55;transform:scale(1)}}80%,100%{{opacity:0;transform:scale(2.6)}}}}
@media (prefers-color-scheme:dark){{
 .bg{{fill:#0C1117}} .sf{{fill:#131A22}} .s2{{fill:#1A232D}} .ln{{stroke:#26323F}} .lnf{{fill:#26323F}}
 .ink{{fill:#E4EAF0}} .mu{{fill:#8E9BAA}} .ac{{fill:#58A2EE}} .acs{{fill:#132B44}} .acst{{stroke:#58A2EE}}
 .mk{{fill:#F2B84B}} .mks{{fill:#3A2E12}} .mkst{{stroke:#F2B84B}} .ok{{fill:#44BD78}} .onac{{fill:#06101C}}
}}
@media (prefers-reduced-motion:reduce){{.flow,.pulse,.qa{{animation:none}}.q1{{opacity:1}}}}
</style>"""


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(title)}"><title>{escape(title)}</title>{STYLE}{body}</svg>\n')


def t(x, y, s, cls, size, weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" {extra}>{escape(s)}</text>')


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")


def mono_w(s, size):  # monospace advance is ~0.6em
    return len(s) * size * 0.6


# ------------------------------------------------------------------ hero
# The hero cycles through these: (question, answer lines, source repo).
HERO_QA = [
    ("Can an LLM be trusted with numbers?",
     ["Only if it never calculates. The campaign analyst plans", "and explains, code does the maths: 40 of 50 new questions",
      "right, against 17 of 50 for a no-LLM baseline."], "campaign-analyst"),
    ("How do you stop AI emails making false claims?",
     ["Check every sentence against the product documents.", "The B2B copilot blocked 15 of 17 false claims in testing,",
      "and a person still approves every email."], "nba-copilot"),
    ("What do late deliveries really cost?",
     ["Only 6.8% of Olist's delivered orders were late, yet they", "drew 32.5% of all 1-2 star reviews. Start with Rio:",
      "it accounts for 23% of the late orders."], "olist-delivery-experience-analysis"),
]


def hero():
    W, H = 1200, 440
    b = [f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="18" class="bg ln" stroke-width="1"/>']
    # status pill
    pill = "Open to full-time roles · Bhopal, India"
    pw = mono_w(pill, 13) + 44
    b.append(f'<rect x="48" y="44" width="{pw}" height="32" rx="16" class="sf ln" stroke-width="1"/>')
    b.append('<circle cx="66" cy="60" r="4.5" class="ok pulse"/><circle cx="66" cy="60" r="4.5" class="ok"/>')
    b.append(t(80, 64.5, pill, "ink m", 13, 500))
    # name
    b.append(t(44, 160, "Ratneshwar", "ink d", 86, 800, extra='letter-spacing="-3"'))
    b.append(t(44, 242, "Pandey", "ac d", 86, 800, extra='letter-spacing="-3"'))
    # lead with highlighter
    b.append(f'<rect x="119" y="279" width="436" height="11" class="mks"/>')
    b.append(t(48, 288, "I build", "mu b", 20, extra='textLength="64" lengthAdjust="spacingAndGlyphs"'))
    b.append(t(121, 288, "multi-agent AI systems that cite their sources", "ink b", 20, 500,
               extra='textLength="432" lengthAdjust="spacingAndGlyphs"'))
    b.append(t(48, 318, "— and the data, full-stack and cloud plumbing that", "mu b", 20))
    b.append(t(48, 348, "gets them to production.", "mu b", 20))
    # facts
    facts = [("LAST ROLE", "SWE Intern, KPMG"), ("DEGREE", "B.Tech CSE · 7.98"),
             ("DSA", "700+ solved"), ("HACKATHON", "1st, Infineon")]
    b.append(f'<line x1="48" y1="372" x2="592" y2="372" class="ln" stroke-width="1"/>')
    for i, (k, v) in enumerate(facts):
        x = 48 + i * 140
        b.append(t(x, 396, k, "mu m", 11, 500, extra='letter-spacing="1"'))
        b.append(t(x, 418, v, "ink b", 14.5, 500))

    # agent card
    cx, cy, cw, ch = 640, 40, 512, 360
    b.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="14" class="sf ln" stroke-width="1"/>')
    b.append(t(cx + 20, cy + 36, "Ask my portfolio", "ink d", 20, 700))
    b.append(t(cx + cw - 20, cy + 35, "SUPERVISOR → INDEXES → CITATIONS", "mu m", 10.5, 500, "end", 'letter-spacing="0.8"'))
    b.append(f'<rect x="{cx+20}" y="{cy+52}" width="{cw-110}" height="40" rx="9" class="bg ln" stroke-width="1"/>')
    for i, (q, _, _) in enumerate(HERO_QA, 1):
        b.append(f'<g class="qa q{i}">' + t(cx + 34, cy + 77, q, "ink b", 15) + '</g>')
    b.append(f'<rect x="{cx+cw-82}" y="{cy+52}" width="62" height="40" rx="9" class="ac"/>')
    b.append(t(cx + cw - 51, cy + 77, "Run", "onac b", 15, 600, "middle"))
    # graph (site geometry scaled 0.86, offset)
    gx, gy, s = cx + 20, cy + 106, 0.86
    def R(x, y, w=96, h=34):
        return x * s + gx, y * s + gy, w * s, h * s
    nodes = [("question", 10, 68, "on"), ("supervisor", 118, 68, "on"), ("projects", 226, 14, "hit"),
             ("stack", 226, 68, ""), ("profile", 226, 122, ""), ("citations", 334, 68, "on"), ("answer", 442, 68, "on")]
    edges = [("M106 85 H118", True), ("M214 85 C220 85 220 31 226 31", True), ("M214 85 H226", False),
             ("M214 85 C220 85 220 139 226 139", False), ("M322 31 C328 31 328 85 334 85", True),
             ("M322 85 H334", False), ("M322 139 C328 139 328 85 334 85", False), ("M430 85 H442", True)]
    b.append(f'<g transform="translate({gx} {gy}) scale({s})">')
    for d, on in edges:
        b.append(f'<path d="{d}" fill="none" stroke-width="1.6" class="{"acst flow" if on else "ln"}"/>')
    for label, x, y, st in nodes:
        fill = {"on": "acs", "hit": "mks", "": "sf"}[st]
        stroke = {"on": "acst", "hit": "mkst", "": "ln"}[st]
        b.append(f'<rect x="{x}" y="{y}" width="96" height="34" rx="7" class="{fill} {stroke}" stroke-width="1.3"/>')
        b.append(t(x + 48, y + 21.5, label, ("ink" if st else "mu") + " m", 12, 500, "middle"))
    b.append('</g>')
    # answer
    ay = cy + 262
    b.append(t(cx + 20, ay, "GROUNDED ANSWER", "mu m", 10.5, 500, extra='letter-spacing="0.8"'))
    for i, (_, lines, repo) in enumerate(HERO_QA, 1):
        g = [t(cx + cw - 20, ay, repo, "ac m", 11, 600, "end")]
        g += [t(cx + 20, ay + 24 + j * 21, ln, "ink b", 14.5) for j, ln in enumerate(lines)]
        b.append(f'<g class="qa q{i}">' + "".join(g) + '</g>')
    b.append(t(cx + 20, cy + ch + 26, "▶ Interactive portfolio — ratneshwarpandey12220865.github.io", "ac m", 13, 500))
    write("hero.svg", svg(W, H, "".join(b), "Ratneshwar Pandey — builds multi-agent AI systems that cite their sources. Open to full-time roles."))


# ------------------------------------------------------------------ section headers
def section(name, title, sub):
    W, H = 1200, 92
    b = [t(0, 50, title, "ink d", 40, 750, extra='letter-spacing="-1"'),
         t(0, 80, sub, "mu b", 16)]
    write(f"section-{name}.svg", svg(W, H, "".join(b), f"{title} — {sub}"))


# ------------------------------------------------------------------ project cards
PROJECTS = [
    ("nba", "AI AGENT · ML RANKING · CLAIM CHECKER", "B2B Next-Best-Action Copilot",
     ["Ranks business customers, picks a card to pitch and drafts", "the email. Unsupported claims are blocked; a human approves."],
     ["LangGraph", "Qwen2.5 3B", "scikit-learn", "NLI", "Streamlit"], "15 / 17", "false claims blocked in testing", True),
    ("campaign", "AI AGENT · A/B TESTS · UPLIFT", "Campaign Analyst Agent",
     ["Ask a marketing question in plain English. The LLM plans and", "explains, code calculates, and every number is checked."],
     ["LangGraph", "Qwen2.5 3B", "DuckDB", "Uplift models", "Streamlit"], "80% vs 34%", "agent vs no-LLM baseline, 50 questions", True),
    ("ndr", "AI AGENT · MULTILINGUAL · LIVE APP", "Dellivery NDR Rescue Agent",
     ["Chats with customers after a failed COD delivery, rebooks or", "fixes the address, and writes the outcome to the TMS."],
     ["FastAPI", "DeepSeek", "PostgreSQL", "PII masking", "Ops console"], "4 languages", "English, Hinglish, Hindi and Tamil", True),
    ("pbimulti", "POWER BI · DATA QUALITY", "Multi-Source Power BI Dashboard",
     ["PostgreSQL, CSV and Excel in one Power BI model, with a page", "that hunts duplicates, gaps and totals that don't match."],
     ["Power BI", "DAX", "PostgreSQL", "SQL", "Power Query"], "~99,000", "orders, run through 9 quality checks", True),
    ("pbimigration", "POWER BI · RECONCILIATION", "Excel to Power BI Migration",
     ["A monthly Excel sales report rebuilt as a star schema, then", "reconciled by month, category and region."],
     ["Power BI", "DAX", "Star schema", "SUMIFS", "Data mapping"], "78 / 78", "detail rows match; $109.8M in both"),
    ("monthly", "EXCEL · POWER QUERY · VBA", "Automated Monthly Reporting",
     ["One button combines a folder of messy CSVs, cleans them,", "refreshes pivots and charts, and exports the PDF."],
     ["Excel", "Power Query", "VBA", "Pivot tables"], "1 click", "12 files, 30,726 lines → one PDF"),
    ("olist", "ANALYTICS · SQL · LOOKER STUDIO", "Late Deliveries & Reviews",
     ["Do late deliveries hurt? 96,470 orders analysed in SQL, with", "headline numbers re-checked in pandas."],
     ["SQL", "SQLite", "pandas", "PySpark", "Looker Studio"], "6.8% → 32.5%", "late orders → share of 1-2★ reviews"),
    ("cookie", "A/B TEST · DECISION MEMO", "Cookie Cats Launch Decision",
     ["Should the game move its first gate from level 30 to 40?", "A failed split check, honest limits, and a one-page memo."],
     ["Python", "SciPy", "pandas", "Excel calculator"], "Don't ship", "day-7 retention -0.82 pp, p = 0.002"),
    ("kpi", "DATA PIPELINE · ALERTS", "Automated Weekly KPI Report",
     ["Loads, cleans, checks and reports 7 KPIs with one command.", "A bad week is refused whole, never half-loaded."],
     ["Python", "SQL", "SQLite", "pandas", "HTML report"], "3 weeks early", "crisis flagged before the late-delivery peak"),
    ("crypto", "RUST · BITCOIN · SOLANA", "Crypto Payment Gateway",
     ["Non-custodial: a fresh address per invoice, unsigned PSBT", "refunds, reorg handling. Runs on test networks only."],
     ["Rust", "Axum", "PostgreSQL", "Redis", "Bitcoin Core", "Docker"], "0 keys held", "the server can't move merchant funds"),
    ("fraud", "FINTECH · REAL-TIME ML", "FraudShield",
     ["Scores transactions as they arrive and streams alerts, each", "with a SHAP explanation, to analysts over WebSockets."],
     ["FastAPI", "XGBoost", "SHAP", "React", "PostgreSQL", "Celery"], "0.78 recall", "0.4% false positives, synthetic test set"),
    ("payrecon", "FINTECH · MATCHING ENGINE", "PayRecon",
     ["Multi-tenant SaaS that reconciles ledgers against bank and", "gateway files, and flags what's missing or unusual."],
     ["FastAPI", "Pandera", "RapidFuzz", "React", "PostgreSQL"], "5 passes", "from exact to fuzzy, each with a confidence"),
    ("creditwise", "FINTECH · CREDIT RISK", "CreditWise",
     ["Loan platform for customers, officers and admins. The model", "explains the risk; a person makes the decision."],
     ["FastAPI", "scikit-learn", "SHAP", "React", "Razorpay test"], "0.893 AUC", "held-out test, synthetic applicants"),
    ("excel", "EXCEL · DASHBOARDS · AUTOMATION", "Expense & Budget Tracker (Excel)",
     ["Statement CSVs in, formula-driven Excel dashboard out:", "KPI cards, budget flags, charts, self-categorizing rows."],
     ["Excel", "SUMIFS", "INDEX/MATCH", "Tables", "VBA", "Python"], "4,700 / 4,700", "Excel values matching a Python check"),
    ("encore", "FULL-STACK · TDD · CONCURRENCY", "Encore: Ticket Booking",
     ["Ticket booking that can't oversell: one conditional UPDATE,", "races forced in tests, every rule written test-first."],
     ["FastAPI", "PostgreSQL", "React 19", "TypeScript", "134 tests"], "30 → 5", "parallel requests for 5 seats → 5 bookings"),
    ("supplychain", "MULTI-AGENT · MONTE CARLO · HITL", "Supply Chain Disruption Agent",
     ["Seven LangGraph agents detect, price and fix disruptions;", "safe plans auto-run, risky ones wait for a planner."],
     ["LangGraph", "DeepSeek", "FastAPI", "Next.js", "TimescaleDB", "pgvector"], "10k runs", "Monte Carlo per disruption"),
    ("migration", "AGENTS · AST CODEMODS · SANDBOX", "Codebase Migration Agent",
     ["Python 2 → 3 and CJS → ESM, one dependency layer at a time,", "tested in Docker, self-healing, one stacked PR per layer."],
     ["LangGraph", "Tree-sitter", "LibCST", "Docker", "DeepSeek"], "rules → LLM", "codemods first, model for judgement"),
    ("clinical", "HEALTHCARE AI · PHI SAFETY", "Clinical Operations Coordinator",
     ["Admin AI that masks patient identifiers before any LLM call", "and keeps every draft in a clinician approval queue."],
     ["FastAPI", "Hugging Face", "Claude", "FHIR", "HL7", "RBAC"], "3 passes", "of PHI masking; a surviving ID blocks the call"),
    ("deepflow", "WORKFLOW BUILDER · AGENTS · RAG", "DeepFlow",
     ["n8n-style canvas where LLM, agent, RAG and approval nodes", "are first-class; describe a flow in English to draft it."],
     ["Next.js", "React Flow", "Express", "BullMQ", "pgvector"], "9 nodes", "one queue job each, DAG-validated"),
    ("gazette", "AI AGENTS · OCR · CITATIONS", "Government Gazette Intelligence Agent",
     ["Searches, OCRs and extracts Indian state + national gazettes,", "then answers questions with verified citations."],
     ["Python", "FastAPI", "DeepSeek", "Tesseract", "PyMuPDF", "Next.js"], "7 + 1", "specialist agents + supervisor"),
    ("taskpilot", "AGENTS · HUMAN-IN-THE-LOOP", "TaskPilot",
     ["An autonomous agent that plans, acts, and pauses for a", "human's approval before anything risky."],
     ["LangGraph", "MCP", "FastAPI", "SQLite", "Pytest"], "plan → gate → act", "risky steps wait for a human"),
    ("router", "LLM COST · EVALUATION", "Hybrid SLM + LLM Router",
     ["Answers most queries on a local 3B model, escalates only", "what needs a frontier model — and proves the savings."],
     ["Python", "Ollama", "Groq", "qwen2.5:3b", "38 tests"], "3B → 120B", "escalate only on low confidence"),
    ("documind", "RAG · PAGE CITATIONS", "DocuMind RAG",
     ["Ask your PDFs anything and get answers with clickable", "page citations, rendered on the spot."],
     ["FastAPI", "Next.js", "Qdrant", "Ollama", "DeepSeek", "Docker"], "hybrid + rerank", "retrieval before generation"),
    ("research", "MULTI-AGENT · SERVERLESS", "Multi-Agent Research Assistant",
     ["Four LangGraph agents research, summarise, fact-check and", "write the report, streaming progress over SSE."],
     ["LangGraph", "FastAPI", "React", "PostgreSQL", "Celery", "Lambda"], "~60%", "less manual research time"),
    ("resume", "RAG · CAREER COACH", "AI Resume Analyzer",
     ["A six-step LangGraph pipeline: skills, gaps for 8 target", "roles via RAG, and a prioritised improvement plan."],
     ["LangGraph", "ChromaDB", "DeepSeek", "FastAPI", "React", "Docker"], "~85%", "user-reported relevance"),
    ("ecommerce", "JAVA · MICROSERVICES", "E-Commerce Platform",
     ["Five Spring Boot services behind an API gateway, with a", "Next.js storefront and a Dockerised local stack."],
     ["Java 17", "Spring Boot", "PostgreSQL", "Redis", "Next.js", "Docker"], "320 → 45 ms", "catalog query time"),
    ("pm", "FULL-STACK · REAL-TIME", "Project Management Platform",
     ["Jira/Notion-style workspaces: GraphQL kanban boards,", "live notifications and role-based teams."],
     ["Next.js", "GraphQL", "FastAPI", "PostgreSQL", "Redis", "Celery"], "kanban + RBAC", "live updates via Redis pub/sub"),
]


def card(pid, doms, title, lines, tags, metric, mlabel, new=False):
    W, H = 590, 260
    b = [f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" class="sf ln" stroke-width="1"/>',
         t(26, 38, doms, "mu m", 11.5, 500, extra='letter-spacing="0.9"'),
         t(W - 26, 38, "open ↗", "ac m", 12, 500, "end")]
    if new:
        b += [f'<rect x="{W-140}" y="21" width="50" height="24" rx="6" class="ok"/>',
              t(W - 115, 37.5, "NEW", "onac m", 12, 700, "middle", 'letter-spacing="1"')]
    b += [
         t(26, 76, title, "ink d", 23, 700, extra='letter-spacing="-0.3"'),
         t(26, 106, lines[0], "mu b", 15), t(26, 128, lines[1], "mu b", 15)]
    x, y = 26, 150
    for tg in tags:
        w = mono_w(tg, 12) + 16
        if x + w > W - 26:
            x, y = 26, y + 30
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="24" rx="5" class="s2"/>')
        b.append(t(x + 8, y + 16.5, tg, "ink m", 12, 500))
        x += w + 6
    b.append(f'<line x1="26" y1="{H-58}" x2="{W-26}" y2="{H-58}" class="ln" stroke-width="1"/>')
    b.append(t(26, H - 22, metric, "ink d", 27, 750, extra='letter-spacing="-0.5"'))
    b.append(t(W - 26, H - 26, mlabel, "mu b", 13.5, 400, "end"))
    write(f"card-{pid}.svg", svg(W, H, "".join(b), f"{title}: {' '.join(lines)} {metric} {mlabel}"))


# ------------------------------------------------------------------ stack explorer
STACK = [
    ("AI / ML", [("scikit-learn", 6), ("LangGraph", 4), ("OpenAI SDK", 3), ("LangChain", 2), ("HF Transformers", 2), ("XGBoost", 2), ("SHAP", 2)]),
    ("Backend", [("FastAPI", 9), ("SQLAlchemy", 6), ("Alembic", 5), ("Celery", 4), ("Rust / Axum", 1)]),
    ("Frontend", [("React", 6), ("TypeScript", 6), ("Tailwind CSS", 5), ("Recharts", 3), ("Streamlit", 3), ("Next.js", 2)]),
    ("Data & BI", [("pandas", 9), ("PostgreSQL", 8), ("Excel", 7), ("Redis", 6), ("SciPy", 3), ("Power BI", 2), ("DuckDB", 1)]),
    ("Ship & test", [("Pytest", 10), ("GitHub Actions", 10), ("Docker", 8), ("Prometheus", 3), ("Playwright", 2), ("Terraform", 1)]),
]


def stack():
    W = 1200
    colw = W / 5
    rows = max(len(i) for _, i in STACK)
    H = 58 + rows * 32 + 44
    mx = max(c for _, i in STACK for _, c in i)
    b = []
    for ci, (g, items) in enumerate(STACK):
        x = ci * colw
        b.append(t(x, 22, g.upper(), "mu m", 12, 600, extra='letter-spacing="1"'))
        for ri, (name, n) in enumerate(items):
            y = 58 + ri * 32
            b.append(t(x, y, name, "ink b", 15))
            bw = max(6, n / mx * 60)
            b.append(f'<rect x="{x + colw - 44 - bw}" y="{y - 9}" width="{bw}" height="6" rx="3" class="ac"/>')
            b.append(t(x + colw - 24, y, str(n), "mu m", 12, 500, "end"))
    b.append(t(0, H - 8, "Bars = how many of my 20 most recently updated public repos use it, counted from their files (December 2026).", "mu b", 13))
    write("stack.svg", svg(W, H, "".join(b), "Tech stack, counted from the files of my 20 most recently updated public repositories"))


# ------------------------------------------------------------------ experience
def experience():
    W = 1200
    rows = [
        ("Now", "Looking for my first full-time role", "AI/ML engineering · Full-stack · Cloud & DevOps",
         ["Shipping agent projects — B2B Copilot, Campaign Analyst, NDR Rescue Agent — while I interview."], True),
        ("Jan – Jul 2026", "Software Engineer Intern", "KPMG",
         ["Built full-stack enterprise apps with React and FastAPI in Agile/Scrum sprints.",
          "Wrote Playwright test automation that streamlined regression testing.",
          "Built web-scraping pipelines that automated data collection for project teams."], False),
        ("Sep 2022 – Jul 2026", "B.Tech, Computer Science & Engineering", "Lovely Professional University · CGPA 7.98 / 10", [], False),
    ]
    b, y = [], 30
    for i, (when, title, org, bullets, now) in enumerate(rows):
        if i:
            b.append(f'<line x1="0" y1="{y-30}" x2="{W}" y2="{y-30}" class="ln" stroke-width="1"/>')
        b.append(t(0, y, when, "mu m", 13.5, 500))
        b.append(t(210, y, title, ("ok" if now else "ink") + " d", 21, 700))
        b.append(t(210, y + 26, org, "mu b", 15))
        yy = y + 54
        for bl in bullets:
            b.append(f'<circle cx="216" cy="{yy-5}" r="2.5" class="ac"/>')
            b.append(t(228, yy, bl, "ink b", 15))
            yy += 24
        y = yy + (34 if bullets else 8) + 12
    H = y - 20
    write("experience.svg", svg(W, H, "".join(b), "Experience: KPMG Software Engineer Intern 2026; B.Tech CSE LPU 2022–2026; open to full-time roles"))


# ------------------------------------------------------------------ recognition
def recognition():
    W, H = 1200, 250
    b = [t(0, 20, "ACHIEVEMENTS", "mu m", 12, 600, extra='letter-spacing="1"'),
         t(620, 20, "CERTIFICATIONS", "mu m", 12, 600, extra='letter-spacing="1"')]
    ach = [("1st", "Infineon Hackathon — “Defend the Kingdom”", "Real-time strategy solution shipped in 24 hours."),
           ("700+", "Competitive programming", "Problems solved on LeetCode, CodeChef and HackerRank.")]
    for i, (big, h, s) in enumerate(ach):
        y = 78 + i * 92
        b.append(t(0, y + 6, big, "mk d", 44, 800))
        b.append(t(118, y - 8, h, "ink b", 16, 600))
        b.append(t(118, y + 16, s, "mu b", 15))
    certs = ["Cloud Computing — NPTEL, IIT Kharagpur", "Prompt Engineering for LLMs — Coursera",
             "Supervised ML: Regression & Classification — Coursera", "Generative AI for Everyone — DeepLearning.AI"]
    for i, c in enumerate(certs):
        y = 62 + i * 46
        if i:
            b.append(f'<line x1="620" y1="{y-28}" x2="{W}" y2="{y-28}" class="ln" stroke-width="1"/>')
        b.append(t(620, y, "2024", "mu m", 13, 500))
        b.append(t(680, y, c, "ink b", 15.5))
    write("recognition.svg", svg(W, H, "".join(b), "Recognition: 1st place Infineon Hackathon; 700+ DSA problems; four 2024 certifications"))


# ------------------------------------------------------------------ contact
def contact():
    W, H = 1200, 250
    b = [f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="18" class="bg ln" stroke-width="1"/>',
         t(48, 86, "Hiring for AI, data,", "ink d", 50, 800, extra='letter-spacing="-1.5"'),
         t(48, 142, "full-stack or cloud?", "ink d", 50, 800, extra='letter-spacing="-1.5"'),
         t(48, 180, "I reply to every email. A short note about the role and team is plenty.", "mu b", 17)]
    mail = "pandeyratneshwar1@gmail.com"
    b.append(t(48, 222, mail, "ink m", 20, 600))
    b.append(f'<rect x="48" y="229" width="{mono_w(mail, 20)}" height="2.5" class="ac"/>')
    b.append(f'<rect x="{W-230}" y="196" width="182" height="40" rx="9" class="ac"/>')
    b.append(t(W - 139, 221, "Email me  →", "onac b", 15, 600, "middle"))
    write("contact.svg", svg(W, H, "".join(b), "Hiring for AI, data, full-stack or cloud? Email pandeyratneshwar1@gmail.com"))


if __name__ == "__main__":
    hero()
    section("projects", "Projects", "Pick a field to open it. Every card carries the number I'd defend in an interview.")
    section("new", "Just shipped", "Four recent highlights. Click a card for the repo.")
    section("guess", "Guess the result", "Four real questions from my repos. Make a guess, then click to check.")
    section("stack", "Stack", "What my recent repos are actually built with.")
    section("experience", "Experience", "Internship, degree, and what I'm doing now.")
    section("recognition", "Recognition", "Hackathon, problem solving, certifications.")
    section("stats", "Activity", "Live from GitHub.")
    for p in PROJECTS:
        if p[0] != "resume":  # listed in the "More projects" table instead
            card(*p)
    stack()
    experience()
    recognition()
    contact()
    print("wrote", len(list(OUT.glob("*.svg"))), "svgs to", OUT)
