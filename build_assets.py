"""Build the profile README and its graphics in the style of the portfolio site.

    pip install fonttools brotli
    node sync_projects.mjs ../ratneshwarpandey12220865.github.io/index.html   # refresh projects.json
    python build_assets.py                                                    # writes assets/*.svg and README.md

GitHub removes CSS and scripts from a README, so each block is an SVG. It carries its own styles, its
animation and the few letters of IBM Plex it needs. Most blocks have a second version for phones (-m).
"""
import base64
import html
import io
import json
import math
import random
from collections import Counter
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "assets"
USER = "RatneshwarPandey12220865"
SITE = "https://ratneshwarpandey12220865.github.io/"
MAIL = "pandeyratneshwar1@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/ratneshwar-pandey-a91bb5244"
P = json.loads((ROOT / "projects.json").read_text(encoding="utf-8"))
BY = {p["name"]: p for p in P}
N = len(P)
AI = sum("AI/ML" in p["cat"] for p in P)
LANGS = Counter(p["lang"] for p in P)

W, HALF, M = 826, 413, 400  # full width, half width, phone width

# ------------------------------------------------------------------ colours and fonts, from the site
BG, RAISED, RAISED2, WELL = "#0c0e0b", "#15180f", "#1c2016", "#0f110c"
LINE, SOFT = "#33392a", "#22261a"
TEXT, DIM, FAINT = "#eef0e4", "#a8ac98", "#7d826f"
AMBER, CYAN, DANGER, OK = "#ffb454", "#7fe0c9", "#e0684f", "#8fbf6f"
LANG_COLOR = {"TypeScript": CYAN, "JavaScript": AMBER, "Python": OK, "Java": DANGER, "EJS": "#c98f3f",
              "Rust": "#d98a6a", "DAX": "#f2c811", "VBA": "#5fa777", "HCL": "#a48be0"}
FACES = {"m": ("PlexMono", 400, "IBMPlexMono-Regular"), "mb": ("PlexMono", 600, "IBMPlexMono-SemiBold"),
         "s": ("PlexSans", 400, "IBMPlexSans-Regular"), "sb": ("PlexSans", 600, "IBMPlexSans-SemiBold"),
         "b": ("PlexSans", 700, "IBMPlexSans-Bold")}
FONTS = {k: TTFont(ROOT / "fonts" / f"{f}.woff2") for k, (_, _, f) in FACES.items()}
WIDTHS = {k: ({c: f["hmtx"][g][0] / f["head"].unitsPerEm for c, g in f.getBestCmap().items()}) for k, f in FONTS.items()}
used = {k: set() for k in FACES}  # letters used by the SVG being drawn
uid = 0


def width(s, face, size):
    return sum(WIDTHS[face].get(ord(c), 0.62) for c in s) * size


def wrap(s, face, size, room):
    lines, cur = [], ""
    for word in s.split():
        trial = f"{cur} {word}".strip()
        if cur and width(trial, face, size) > room:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    return lines + [cur]


def t(x, y, s, face="s", size=13.5, fill=DIM, anchor="start", extra=""):
    used[face].update(s)
    return f'<text x="{x:g}" y="{y:g}" class="{face}" font-size="{size:g}" fill="{fill}" text-anchor="{anchor}" {extra}>{html.escape(s, quote=False)}</text>'


def para(x, y, s, room, face="s", size=13.5, lead=20, fill=DIM, limit=None):
    """Wrapped text. Returns the SVG and the baseline after the last line."""
    lines = wrap(s, face, size, room)
    if limit and len(lines) > limit:
        raise ValueError(f"{len(lines)} lines, room for {limit}: {s[:60]}")
    return "".join(t(x, y + i * lead, ln, face, size, fill) for i, ln in enumerate(lines)), y + len(lines) * lead


def rect(x, y, w, h, r=0, fill="none", stroke=None, extra=""):
    s = f' stroke="{stroke}"' if stroke else ""
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{fill}"{s} {extra}/>'


def face_css(key):
    """The letters this SVG uses, as an embedded font."""
    f = TTFont(ROOT / "fonts" / f"{FACES[key][2]}.woff2")
    opt = subset.Options(flavor="woff2", layout_features=["kern"], hinting=False, desubroutinize=True, name_IDs=[])
    sub = subset.Subsetter(opt)
    sub.populate(text="".join(used[key]))
    sub.subset(f)
    buf = io.BytesIO()
    f.flavor = "woff2"
    f.save(buf)
    fam, weight, _ = FACES[key]
    return f"@font-face{{font-family:{fam};font-weight:{weight};src:url(data:font/woff2;base64,{base64.b64encode(buf.getvalue()).decode()}) format('woff2');font-display:swap}}"


CSS = """
.m,.mb{font-family:PlexMono,ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}.mb{font-weight:600}
.s,.sb,.b{font-family:PlexSans,'Segoe UI',system-ui,Helvetica,Arial,sans-serif}.sb{font-weight:600}.b{font-weight:700}
@keyframes pulse{0%{opacity:.6;transform:scale(1)}80%,100%{opacity:0;transform:scale(2.8)}}
@keyframes show{to{opacity:1}}
@keyframes twinkle{50%{opacity:.25}}
@keyframes d1{50%{transform:translate(16px,10px)}}
@keyframes d2{50%{transform:translate(-14px,12px)}}
@keyframes flow{to{stroke-dashoffset:-20}}
@keyframes grow{from{transform:scaleX(0)}}
@keyframes blink{50%{opacity:0}}
.pulse{animation:pulse 2.4s ease-out infinite;transform-box:fill-box;transform-origin:center}
.show{opacity:0;animation:show .5s ease-out forwards}.tw{animation:twinkle 4s ease-in-out infinite}
.d1{animation:d1 17s ease-in-out infinite}.d2{animation:d2 21s ease-in-out infinite}
.flow{stroke-dasharray:5 5;animation:flow 1s linear infinite}
.grow{transform-box:fill-box;transform-origin:left;animation:grow 1.4s cubic-bezier(.16,1,.3,1) both}
.blink{animation:blink 1s steps(1) infinite}
"""
CALM = ("@media (prefers-reduced-motion:reduce){*{animation:none!important}.show,.keep{opacity:1!important}.alt{opacity:0!important}}")


def save(name, w, h, body, title, css="", alt_bg=BG):
    global used
    fonts = "".join(face_css(k) for k in FACES if used[k])
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h:g}" viewBox="0 0 {w} {h:g}" role="img" '
           f'aria-label="{html.escape(title)}"><title>{html.escape(title)}</title><style>{fonts}{CSS}{css}{CALM}</style>'
           f'{rect(0, 0, w, h, 0, alt_bg) if alt_bg else ""}{body}</svg>\n')
    (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
    used = {k: set() for k in FACES}


def both(fn, name, title, **kw):
    """Draw a block for desktop and for phones."""
    for w, suffix in ((W, ""), (M, "-m")):
        h, body, css = fn(w, **kw)
        save(name + suffix, w, h, body, title, css)


def tag_row(x, y, room, tags, size=10.5, rows=1):
    b, cx, row = "", x, 0
    for tg in tags:
        tw = width(tg, "m", size) + 14
        if cx + tw > x + room:
            row, cx = row + 1, x
            if row >= rows:
                break
        b += rect(cx, y + row * 26, tw, 20, 5, RAISED2, SOFT) + t(cx + 7, y + row * 26 + 13.8, tg, "m", size, CYAN)
        cx += tw + 6
    return b


def plain(s):
    return html.unescape(s)


SHORT = {
    "campaign-analyst": "Ask a marketing question in plain English. The LLM plans and explains but never calculates: code does the maths, and every number in the reply is checked.",
    "pagerpilot": "Alerts in, postmortem out. Claude investigates incidents through read-only MCP tools, proposes a fix, waits for approval, runs it and checks the recovery.",
    "faultline": "Breaks an application's dependencies on purpose and measures what survives, then checks that the data is still correct.",
    "nba-copilot": "Ranks business customers, picks which card to pitch and drafts the email. A checker blocks unsupported claims, and a person approves every email.",
    "routeslip-ai-operations": "Six back-office workflows, from invoices to onboarding. Agents read, look up and draft; people decide on anything that books money, changes a record or sends an email.",
    "switchyard-integration-agent": "Ask in one sentence and it works across a company's CRM, ERP, mail and chat, then drafts the emails and waits. Nothing is sent until a person approves it. The connected systems are simulated.",
}


def brief(p, limit=190):
    """The first sentences of the site's description that fit a card."""
    if p["name"] in SHORT:
        return SHORT[p["name"]]
    out = ""
    for s in plain(p["desc"]).replace(". ", ".|").split("|"):
        if out and len(out) + len(s) > limit:
            break
        out = f"{out} {s}".strip()
    return out


# ------------------------------------------------------------------ hero: top bar, headline, terminal, numbers
TERMINAL = [("$", "whoami"), ("", "Ratneshwar Pandey — AI/ML, data + full-stack engineer"), ("$", "cat focus.txt"),
            ("", "agents with guardrails, RAG with citations, test-driven backends"), ("$", "ls projects/ | wc -l"), ("", str(N)),
            ("$", "git log -3 --format=%s"), ("new", "Switchyard: one ask, four systems"), ("new", "Marginalia: 348 checks, 0 leaks"),
            ("new", "Faultline: breaks it first"), ("$", "echo $STATUS"), ("", "open to opportunities →")]


def terminal(x, y, w):
    size, lead, cy, at = 12, 21, y + 58, 0.5
    b = ""
    for kind, s in TERMINAL:
        if kind == "$":
            tw, dur = width(s, "m", size), 0.05 * len(s)
            total = at + dur
            cid = f"c{int(at * 100)}"
            b += (f'<clipPath id="{cid}"><rect x="{x + 30}" y="{cy - 14}" width="{tw + 4:.0f}" height="20"><animate attributeName="width" '
                  f'values="0;0;{tw + 4:.0f}" keyTimes="0;{at / total:.3f};1" dur="{total:.2f}s" fill="freeze"/></rect></clipPath>')
            b += f'<g class="show" style="animation-delay:{at:.2f}s;animation-duration:.05s">{t(x + 16, cy, "$", "m", size, OK)}</g>'
            b += f'<g clip-path="url(#{cid})">{t(x + 30, cy, s, "m", size, DIM)}</g>'
            at, cy = total + 0.2, cy + lead
            continue
        pad = 40 if kind else 0
        inner = ""
        if kind:
            inner = rect(x + 16, cy - 12, 33, 17, 4, RAISED2, SOFT) + t(x + 22, cy, kind, "m", 10.5, CYAN)
        for ln in wrap(s, "m", size, w - 32 - pad):
            inner += t(x + 16 + pad, cy, ln, "m", size, TEXT)
            cy += lead
        b += f'<g class="show" style="animation-delay:{at:.2f}s">{inner}</g>'
        at += 0.25
    b += f'<g class="show" style="animation-delay:{at:.2f}s">{rect(x + 16, cy - 12, 7, 15, 0, AMBER, extra='class="blink"')}</g>'
    h = cy - y + 12
    dots = "".join(f'<circle cx="{x + 17 + i * 16}" cy="{y + 17}" r="5" fill="{c}"/>' for i, c in enumerate((DANGER, "#e0b04f", OK)))
    frame = (rect(x + .5, y + .5, w - 1, h, 12, "#15180f", LINE) + f'<path d="M{x + 1} {y + 34.5}H{x + w - 1}" stroke="{SOFT}"/>' + dots
             + t(x + 66, y + 21, "whoami.sh", "m", 11, FAINT))
    return frame + b, h


def network(w, h, n):
    """The drifting agent network behind the headline."""
    rnd = random.Random(7)
    b = ""
    for cls in ("d1", "d2"):
        pts = [(rnd.uniform(0, w), rnd.uniform(50, h), rnd.choice([AMBER, AMBER, AMBER, CYAN, OK]), rnd.uniform(1, 2.2)) for _ in range(n)]
        g = ""
        for i, a in enumerate(pts):
            for c in pts[i + 1:]:
                d = math.dist(a[:2], c[:2])
                if d < 120:
                    g += f'<path d="M{a[0]:.0f} {a[1]:.0f}L{c[0]:.0f} {c[1]:.0f}" stroke="{DIM}" stroke-opacity="{(1 - d / 120) * .3:.2f}"/>'
        for i, (x, y, c, r) in enumerate(pts):
            g += f'<circle class="tw" style="animation-delay:{-i * .37:.1f}s" cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{c}"/>'
        b += f'<g class="{cls}" opacity=".75">{g}</g>'
    return b


def hero(w):
    small = w == M
    pad = 20 if small else 28
    b = (f'<defs><radialGradient id="a1" cx=".15" cy=".08" r=".6"><stop stop-color="{AMBER}" stop-opacity=".13"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient>'
         f'<radialGradient id="a2" cx=".95" cy=".1" r=".5"><stop stop-color="{CYAN}" stop-opacity=".1"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>'
         f'<linearGradient id="sh" gradientUnits="userSpaceOnUse" x1="0" x2="420" y1="0" y2="70" spreadMethod="repeat"><stop stop-color="{AMBER}"/><stop offset=".3" stop-color="#ffd9a0"/>'
         f'<stop offset=".55" stop-color="{AMBER}"/><stop offset=".8" stop-color="{CYAN}"/><stop offset="1" stop-color="{AMBER}"/>'
         '<animateTransform attributeName="gradientTransform" type="translate" from="0" to="420" dur="8s" repeatCount="indefinite"/></linearGradient>'
         f'<linearGradient id="ring" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{AMBER}"/><stop offset=".55" stop-color="{CYAN}"/><stop offset="1" stop-color="{OK}"/>'
         '<animateTransform attributeName="gradientTransform" type="rotate" from="0 .5 .5" to="360 .5 .5" dur="6s" repeatCount="indefinite"/></linearGradient>'
         f'<pattern id="grid" width="56" height="56" patternUnits="userSpaceOnUse"><path d="M56 0H0V56" fill="none" stroke="{TEXT}" stroke-opacity=".035"/></pattern>'
         '<clipPath id="av"><rect x="3" y="3" width="62" height="62" rx="13"/></clipPath></defs>')
    # left column
    col = w - 2 * pad if small else 462
    y = 76
    img = base64.b64encode((OUT / "avatar.jpg").read_bytes()).decode()
    left = (f'<g transform="translate({pad} {y})">{rect(0, 0, 68, 68, 16, "url(#ring)")}{rect(2, 2, 64, 64, 14, BG)}'
            f'<image href="data:image/jpeg;base64,{img}" x="3" y="3" width="62" height="62" clip-path="url(#av)"/></g>')
    left += t(pad + 84, y + 24, "Ratneshwar Pandey", "mb", 14, TEXT)
    left += t(pad + 84, y + 43, "AI/ML & full-stack engineer", "m", 12, DIM) + t(pad + 84, y + 60, "Bhopal, India", "m", 12, FAINT)
    y += 88
    pill = "open to full-time roles" if small else "open to full-time AI/ML, full-stack, backend & data roles"
    pw = width(pill, "m", 11.5) + 38
    left += rect(pad + .5, y + .5, pw, 27, 14, "#131a15", "#375a50") + f'<circle class="pulse" cx="{pad + 16}" cy="{y + 14}" r="3.5" fill="{CYAN}"/><circle cx="{pad + 16}" cy="{y + 14}" r="3.5" fill="{CYAN}"/>'
    left += t(pad + 27, y + 18, pill, "m", 11.5, CYAN)
    hs, hl = (29, 35) if small else (35, 41)
    y += 27 + hl + 8
    for s, fill in (("I ship AI systems that show their work —", TEXT), ("agents with guardrails, RAG with citations, apps that can’t oversell.", "url(#sh)")):
        for ln in wrap(s, "b", hs, col):
            left += t(pad, y, ln, "b", hs, fill, extra='letter-spacing="-.4"')
            y += hl
    sub = (f"{N} shipped projects in the last 14 months across FastAPI, Next.js, Spring Boot, Rust, Spark and Power BI. "
           "Real models wired into workflows with tests, guardrails and a human in the loop.")
    s, y = para(pad, y + 2, sub, col, "s", 14.5, 23)
    left += s
    # terminal: beside the text, or under it on a phone
    if small:
        term, th = terminal(pad, y + 4, w - 2 * pad)
        end = y + th + 30
    else:
        _, th = terminal(0, 0, 286)
        term, _ = terminal(w - pad - 286, 76 + (y - 76 - th) / 2, 286)
        end = y + 22
    top = (rect(0, 0, w, 46, 0, "#10130d") + f'<path d="M0 46.5H{w}" stroke="{SOFT}"/><circle class="pulse" cx="{pad + 4}" cy="23" r="4" fill="{OK}"/><circle cx="{pad + 4}" cy="23" r="4" fill="{OK}"/>'
           + t(pad + 18, 27.5, "ratneshwar", "mb", 13.5, TEXT))
    x = pad + 18 + width("ratneshwar", "mb", 13.5)
    top += t(x, 27.5, "@", "mb", 13.5, FAINT) + t(x + 8.1, 27.5, "github", "mb", 13.5, TEXT) + t(x + 8.1 + width("github", "mb", 13.5), 27.5, ":~$", "mb", 13.5, FAINT)
    if not small:
        top += t(w - pad, 27.5, "click for the interactive version ↗", "m", 11.5, AMBER, "end")
    # numbers
    stats = [(str(N), "projects shipped, last 14 months"), (str(len(LANGS)), "languages in active use"), (str(AI), "AI / ML projects"), ("1st", "place, Infineon hackathon")]
    cols, cw = (2, w / 2) if small else (4, w / 4)
    st = f'<path d="M0 {end + .5:g}H{w}" stroke="{SOFT}"/>'
    for i, (n, l) in enumerate(stats):
        sx, sy = (i % cols) * cw, end + (i // cols) * 78
        st += t(sx + (pad if i % cols == 0 else 18), sy + 40, n, "mb", 27, AMBER) + t(sx + (pad if i % cols == 0 else 18), sy + 60, l, "s", 11.5, FAINT)
        if i % cols:
            st += f'<path d="M{sx + .5:g} {sy:g}v78" stroke="{SOFT}"/>'
    end += 78 * (4 // cols)
    # marquee
    techs = [k for k, _ in Counter(x for p in P for x in p["tech"]).most_common(22)]
    mx, line = 0, ""
    for tech in techs:
        line += t(mx, end + 26, tech, "m", 12, FAINT)
        mx += width(tech, "m", 12) + 18
        line += f'<path d="M{mx - 1:.0f} {end + 22}l3-3 3 3-3 3z" fill="{LINE}"/>'
        mx += 20
    st += f'<path d="M0 {end + .5:g}H{w}" stroke="{SOFT}"/><g class="mq">{line}<g transform="translate({mx:.0f} 0)">{line}</g></g>'
    css = f"@keyframes mq{{to{{transform:translateX(-{mx:.0f}px)}}}}.mq{{animation:mq 46s linear infinite}}"
    back = rect(0, 0, w, end, 0, "url(#grid)") + rect(0, 0, w, end, 0, "url(#a1)") + rect(0, 0, w, end, 0, "url(#a2)") + network(w, end - 90, 20 if small else 32)
    return end + 42, b + back + top + left + term + st, css


# ------------------------------------------------------------------ section heads
def head(w, num, text, note=""):
    pad = 20 if w == M else 28
    size, lead = (22, 28) if w == M else (26, 33)
    b = f'<path d="M0 .5H{w}" stroke="{SOFT}"/><path d="M{pad} 38.5h22" stroke="{AMBER}"/>' + t(pad + 32, 42, num, "m", 12, FAINT)
    y = 42 + lead + 4
    for ln in wrap(text, "b", size, w - 2 * pad):
        b += t(pad, y, ln, "b", size, TEXT, extra='letter-spacing="-.2"')
        y += lead
    if note:
        s, y = para(pad, y - 4, note, min(w - 2 * pad, 640), "s", 13.5, 20)
        b += s
    return y + 2, b, ""


# ------------------------------------------------------------------ live previews (w is the room inside the card)
def cycle_css(name, n, secs):
    """Frames shown one after another: .{name}0 is the one kept when motion is reduced."""
    on = 100 / n
    return (f"@keyframes {name}{{0%{{opacity:0}}2%,{on - 2:.1f}%{{opacity:1}}{on:.1f}%,100%{{opacity:0}}}}"
            f".{name}{{opacity:0;animation:{name} {secs}s linear infinite both}}")


def viz_sw(x, y, w):
    """Switchyard: a run that stops at the email until a person approves."""
    h = 268
    b = rect(x, y, w, h, 11, WELL, SOFT) + rect(x + 12, y + 12, w - 24, 42, 9, RAISED2)
    b += para(x + 22, y + 29, "Find customers whose orders are delayed and notify the account manager", w - 46, "s", 12, 16, TEXT, 2)[0]
    lanes, top = [30, 48, 66, 84], y + 64
    b += "".join(f'<path d="M{x + 12 + l} {top}v156" stroke="{SOFT}"/>' for l in lanes) + f'<path d="M{x + 20} {top}v156" stroke="{FAINT}" stroke-width="4"/>'
    rows = [("ERP", 48, AMBER, "Look up delayed orders", "8 orders"), ("CRM", 30, CYAN, "Find accounts and managers", "5 matched, 2 not certain"),
            ("Mail", 66, OK, "Email Daniel Okafor", "")]
    css = "@keyframes swd{0%{stroke-dashoffset:160}12%,100%{stroke-dashoffset:0}}"
    for i, (sysname, lane, col, title, sub) in enumerate(rows):
        ry, lx = top + i * 52, x + 12 + lane
        d = f"M{x + 20} {ry + 10}H{lx - 8}q8 0 8 8v4"
        if i < 2:
            d += f"v8q0 8-8 8H{x + 20}"
            b += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.5" stroke-dasharray="160" style="animation:swd 9s {i * .9}s linear infinite backwards"/><circle cx="{lx}" cy="{ry + 24}" r="5" fill="{col}"/>'
        else:
            b += f'<path class="flow" d="{d}" fill="none" stroke="{col}" stroke-width="2.5"/><circle cx="{lx}" cy="{ry + 25}" r="5" fill="{WELL}" stroke="{col}" stroke-width="2.5"/><circle class="done alt" cx="{lx}" cy="{ry + 25}" r="5" fill="{col}"/>'
        sw = width(sysname, "mb", 10) + 11
        b += rect(x + 112, ry + 7, sw, 16, 4, col) + t(x + 117.5, ry + 18.7, sysname, "mb", 10, BG) + t(x + 112 + sw + 7, ry + 19.5, title, "sb", 12.5, TEXT)
        if sub:
            b += t(x + 112, ry + 38, sub, "m", 11, DIM)
    ry = top + 104
    b += f'<g class="wait keep">{t(x + 112, ry + 38, "needs a decision", "m", 11, AMBER)}{t(x + 16, y + h - 15, "nothing sent yet", "m", 11, DIM)}{rect(x + w - 90, y + h - 33, 74, 25, 7, OK)}{t(x + w - 53, y + h - 16.5, "approve", "mb", 11.5, BG, "middle")}</g>'
    b += f'<g class="done alt">{t(x + 112, ry + 38, "sent once", "m", 11, OK)}{t(x + 16, y + h - 15, "✓ approved by a person", "m", 11, OK)}</g>'
    css += ("@keyframes wait{0%,62%{opacity:1}65%,97%{opacity:0}100%{opacity:1}}@keyframes done{0%,62%{opacity:0}65%,97%{opacity:1}100%{opacity:0}}"
            ".wait{animation:wait 9s linear infinite}.done{opacity:0;animation:done 9s linear infinite}")
    return h, b, css


def viz_mg(x, y, w):
    """Marginalia: one question, two people."""
    h = 168
    b = rect(x, y, w, h, 11, WELL, SOFT) + t(x + 14, y + 60, "“What is the salary band for a senior engineer?”", "s", 12.5, DIM)
    names = ["asked by HR", "asked by Sales"]
    for i, n in enumerate(names):
        tw = width(n, "m", 10.5) + 18
        bx = x + 14 + i * 104
        b += rect(bx, y + 14, tw, 22, 11, RAISED, LINE) + t(bx + 9, y + 28.7, n, "m", 10.5, DIM)
        on = rect(bx, y + 14, tw, 22, 11, AMBER) + t(bx + 9, y + 28.7, n, "m", 10.5, "#171200")
        if i == 0:
            a = t(x + 14, y + 86, "Band L3:", "s", 13, TEXT) + rect(x + 69, y + 73, width("INR 1,350,000 to 2,200,000", "s", 13) + 8, 18, 0, "#3b2f1c")
            a += t(x + 73, y + 86, "INR 1,350,000 to 2,200,000", "s", 13, TEXT) + f'<path d="M{x + 15} {y + 103}v32" stroke="{AMBER}" stroke-width="2"/>'
            a += t(x + 25, y + 114, "Salary bands 2026", "m", 11, AMBER) + t(x + 25, y + 131, "Bands, level L3. For the HR team only.", "s", 11.5, DIM)
        else:
            a = t(x + 14, y + 86, "I found nothing about this in the", "s", 13, DIM) + t(x + 14, y + 104, "documents you can read.", "s", 13, DIM)
        b += f'<g class="mg {"keep" if i == 0 else "alt"}" style="animation-delay:{i * 4}s">{on}{a}</g>'
    b += t(x + 14, y + h - 12, "same question, same system", "m", 10, FAINT)
    return h, b, cycle_css("mg", 2, 8)


def viz_mw(x, y, w):
    """Millwright: drift out of the expected band, long before the alarm limit."""
    h = 168
    k = w / 460

    def mid(v):
        return 118 - 11 * math.sin(v / 46) - 5 * math.sin(v / 17)
    up, lo, ln = [], [], []
    for v in range(0, 461, 6):
        drift = ((v - 170) / 290) ** 1.35 * 88 if v > 170 else 0
        up.append(f"{x + v * k:.1f},{y + mid(v) - 12:.1f}")
        lo.insert(0, f"{x + v * k:.1f},{y + mid(v) + 12:.1f}")
        ln.append(f"{x + v * k:.1f},{y + mid(v) - drift + 2.6 * math.sin(v * 1.9):.1f}")
    dx, dy = x + 268 * k, y + mid(268) - (98 / 290) ** 1.35 * 88
    b = rect(x, y, w, h, 11, WELL, SOFT) + f'<polygon points="{" ".join(up + lo)}" fill="{DIM}" fill-opacity=".16"/>'
    b += f'<path d="M{x} {y + 36}H{x + w}" stroke="{DANGER}" stroke-dasharray="5 5"/>' + t(x + 12, y + 27, "alarm limit", "m", 10, FAINT) + t(x + 12, y + 156, "band = normal at this load", "m", 10, FAINT)
    b += f'<polyline class="mwl" pathLength="1" points="{" ".join(ln)}" fill="none" stroke="{TEXT}" stroke-width="1.7"/>'
    b += f'<g class="mws keep"><path d="M{dx:.0f} {y + 46}V{y + 146}" stroke="{AMBER}" stroke-dasharray="3 4"/><circle cx="{dx:.0f}" cy="{dy:.0f}" r="4.5" fill="{AMBER}"/>{t(dx + 7, y + 145, "drift noticed here", "m", 10, AMBER)}</g>'
    css = (".mwl{stroke-dasharray:1;animation:mwl 8s linear infinite}@keyframes mwl{0%{stroke-dashoffset:1}62%,100%{stroke-dashoffset:0}}"
           ".mws{opacity:0;animation:mws 8s linear infinite}@keyframes mws{0%,36%{opacity:0}41%,100%{opacity:1}}")
    return h, b, css


def viz_rs(x, y, w):
    """Routeslip: the steps of the invoice workflow, from its definition."""
    steps = ["Read the invoice", "Find the vendor", "Find the purchase order", "Look for the same invoice", "Match against the order", "Approve invoice for payment", "Book the invoice", "Confirm to the vendor"]
    h = 26 + len(steps) * 30
    b = rect(x, y, w, h, 11, WELL, SOFT)
    for i, s in enumerate(steps):
        ry = y + 13 + i * 30
        gate = i == 5
        if gate:
            b += rect(x + 10, ry + 1, w - 20, 27, 8, "#26200f", "#8a6632") + t(x + w - 20, ry + 18.5, "waits for a person", "m", 10.5, AMBER, "end")
        b += t(x + 20, ry + 18.5, str(i + 1), "m", 10.5, FAINT) + t(x + 42, ry + 19, s, "s", 12.5, TEXT if gate else DIM)
    dots = "".join(f"{i * 12}%{{transform:translateY({i * 30}px)}}" for i in range(5)) + "60%,82%{transform:translateY(150px)}88%{transform:translateY(180px)}96%,100%{transform:translateY(210px)}"
    b += f'<circle class="rsd" cx="{x + 23}" cy="{y + 27.5}" r="9" fill="none" stroke="{AMBER}" stroke-width="1.6"/>'
    return h, b, f".rsd{{animation:rsd 10s cubic-bezier(.16,1,.3,1) infinite}}@keyframes rsd{{{dots}}}"


def viz_ol(x, y, w):
    """Olist: a small share of orders, a large share of bad reviews."""
    h = 176
    b = rect(x, y, w, h, 11, WELL, SOFT)
    for i, (lab, v, col) in enumerate((("orders that arrive late", 6.8, CYAN), ("1-2 star reviews they receive", 32.5, AMBER))):
        ry = y + 24 + i * 62
        b += t(x + 16, ry + 8, lab, "m", 11, DIM) + t(x + w - 16, ry + 8, f"{v}%", "mb", 13, TEXT, "end")
        b += rect(x + 16, ry + 20, w - 32, 13, 6, RAISED2) + rect(x + 16, ry + 20, (w - 32) * v / 100, 13, 6, col, extra='class="grow"')
    b += t(x + 16, y + h - 14, "96,470 delivered orders", "m", 10, FAINT)
    return h, b, ""


VIZ = {"switchyard-integration-agent": viz_sw, "marginalia-knowledge-agent": viz_mg, "millwright-field-service-ai": viz_mw,
       "routeslip-ai-operations": viz_rs, "olist-delivery-experience-analysis": viz_ol}


# ------------------------------------------------------------------ project cards
def body(p, x, y, w, new):
    b = t(x, y + 11, plain(p["kicker"]).upper(), "m", 10, CYAN, extra='letter-spacing=".4"')
    if new:
        b += rect(x + w - 36, y - 2, 36, 18, 5, OK) + t(x + w - 18, y + 10.8, "NEW", "mb", 10, BG, "middle", 'letter-spacing=".8"')
    y += 40
    b += t(x, y, plain(p["title"]), "b", 18, TEXT)
    s, y = para(x, y + 25, brief(p), w, "s", 13.5, 20, limit=6)
    return b + s, y


def foot(p, x, y, w):
    """Tags, result and link, measured from the bottom of the card."""
    met, lab = p["metric"], plain(p["metricLabel"])
    b = tag_row(x, y, w, p["tech"][:6]) + f'<path d="M{x} {y + 35.5}h{w}" stroke="{SOFT}"/>'
    mw = width(met, "mb", 21)
    b += t(x, y + 65, met, "mb", 21, AMBER)
    lines = wrap(lab, "s", 11.5, w - mw - 12)
    if len(lines) > 3:
        raise ValueError(f"{p['name']}: metric label needs {len(lines)} lines")
    for i, ln in enumerate(lines):
        b += t(x + mw + 12, y + 61 - (len(lines) - 2) * 7.5 + i * 15 - (0 if len(lines) > 1 else 4), ln, "s", 11.5, FAINT)
    b += t(x, y + 99, "github.com/…/" + (p["name"] if len(p["name"]) < 30 else p["name"][:27] + "…"), "m", 10.5, FAINT) + t(x + w, y + 99, "view repo ↗", "m", 11.5, TEXT, "end")
    return b


GRAD = f'<defs><linearGradient id="cg" x2="0" y2="1"><stop stop-color="{RAISED2}"/><stop offset="1" stop-color="{RAISED}"/></linearGradient></defs>'


def half(p, h=None, new=False, left=None, draw=True):
    """A half-width card. left: which side of its row it is on (None: on its own)."""
    w = HALF if left is not None else M
    lo, ro = {True: (20, 7), False: (7, 20), None: (12, 12)}[left]
    x, iw, css, v = lo + 18, w - lo - ro - 36, "", ""
    y = 26
    if p["name"] in VIZ:
        vh, v, css = VIZ[p["name"]](x, y, iw)
        y += vh + 18
    b, y = body(p, x, y, iw, new)
    need = y + 116
    h = h or need
    if draw:
        card = GRAD + rect(lo + .5, 7.5, w - lo - ro - 1, h - 15, 14, "url(#cg)", LINE)
        save("card-" + p["name"] + ("-m" if left is None else ""), w, h, card + v + b + foot(p, x, h - 119, iw), f"{plain(p['title'])}: {p['metric']} {plain(p['metricLabel'])}", css)
    for s in used.values():
        s.clear()
    return need


def wide(p, new=False):
    iw = (W - 40 - 36 - 24) / 2
    vh, v, css = VIZ[p["name"]](38, 26, iw)
    x = 38 + iw + 24
    b, y = body(p, x, 28, iw, new)
    h = max(vh + 52, y + 116)
    card = GRAD + rect(20.5, 7.5, W - 41, h - 15, 14, "url(#cg)", LINE)
    v = f'<g transform="translate(0 {(h - 52 - vh) / 2:g})">{v}</g>'
    save("card-" + p["name"], W, h, card + v + b + foot(p, x, h - 119, iw), f"{plain(p['title'])}: {p['metric']} {plain(p['metricLabel'])}", css)
    half(p, new=new)


# ------------------------------------------------------------------ stack
def stack(w):
    pad = 20 if w == M else 28
    bw, y, b = w - 2 * pad - 160, 22, ""
    for i, (lang, n) in enumerate(LANGS.most_common()):
        c = LANG_COLOR.get(lang, "#888")
        b += f'<circle cx="{pad + 4}" cy="{y - 4}" r="4.5" fill="{c}"/>' + t(pad + 18, y, lang, "m", 12.5, DIM)
        b += rect(pad + 110, y - 9, bw, 10, 5, RAISED2, SOFT) + rect(pad + 110, y - 9, max(5, bw * n / N), 10, 5, c, extra=f'class="grow" style="animation-delay:{i * .07:.2f}s"')
        b += t(w - pad, y, f"{n}/{N}", "m", 11.5, FAINT, "end")
        y += 24
    y += 20
    b += f'<path d="M{pad} {y - 4.5}h22" stroke="{AMBER}"/>' + t(pad + 32, y, "every tool, sized by how often it shows up", "m", 12, FAINT)
    y += 18
    counts = Counter(x for p in P for x in p["tech"])
    tools = [c for c in sorted(counts.items(), key=lambda c: (-c[1], c[0].lower())) if c[1] >= 2]
    top, x, rows, row = tools[0][1], pad, [], []
    for name, n in tools:
        size = 15 if n >= top * .7 else 13 if n >= top * .4 else 11.5 if n >= 4 else 10.5
        tw = width(name, "m", size) + width(f" ×{n}", "m", 9.5) + 20
        if x + tw > w - pad:
            rows.append(row)
            row, x = [], pad
        row.append((name, n, size, x, tw))
        x += tw + 8
    for row in rows + [row]:
        rh = max(r[2] for r in row) + 16
        for name, n, size, x, tw in row:
            hot = n >= top * .7
            b += rect(x + .5, y + .5, tw - 1, rh, 7, RAISED, "#c98f3f" if hot else LINE) + t(x + 9, y + rh / 2 + size * .35, name, "m", size, AMBER if hot else TEXT if size > 12 else DIM)
            b += t(x + tw - 9, y + rh / 2 + 3.5, f"×{n}", "m", 9.5, FAINT, "end")
        y += rh + 9
    return y + 14, b, ""


# ------------------------------------------------------------------ timeline, recognition, contact
TIMELINE = [
    ("now", "Open to full-time roles", "AI/ML engineering · full-stack · backend · data · cloud & DevOps", "Shipping while I interview: most recently four AI agents that wait for a person’s approval, four testing tools, and four data pipelines built on Kafka, Spark, dbt and pgvector."),
    ("Jan – Jul 2026", "Software Engineer Intern", "KPMG", "Built full-stack enterprise apps with React and FastAPI in Agile/Scrum sprints, wrote Playwright test automation that streamlined regression testing, and built web-scraping pipelines that automated data collection for project teams."),
    ("Sep 2022 – Jul 2026", "B.Tech, Computer Science & Engineering", "Lovely Professional University · CGPA 7.98 / 10", "DSA and systems coursework, applied to 700+ competitive programming problems and the projects above."),
]


def timeline(w):
    small = w == M
    rail = 30 if small else 196
    x, y, b, dots = rail + 26, 24, "", []
    for i, (when, title, org, text) in enumerate(TIMELINE):
        if small:
            b += t(x, y, when, "m", 11.5, FAINT)
            y += 21
        else:
            b += t(28, y, when, "m", 11.5, FAINT)
        dots.append((y - 5, OK if i == 0 else AMBER))
        b += t(x, y, title, "sb", 15.5, TEXT)
        s, y2 = para(x, y + 20, org, w - x - 24, "m", 11.5, 16, CYAN)
        s2, y = para(x, y2 + 6, text, w - x - 28, "s", 13.5, 21)
        b += s + s2
        y += 20
    line = f'<path d="M{rail} {dots[0][0]}V{dots[-1][0]}" stroke="{LINE}"/><path class="tl" pathLength="1" d="M{rail} {dots[0][0]}V{dots[-1][0]}" stroke="{AMBER}"/>'
    for dy, c in dots:
        line += f'<circle class="pulse" cx="{rail}" cy="{dy}" r="5" fill="{c}"/><circle cx="{rail}" cy="{dy}" r="5.5" fill="{c}" stroke="{BG}" stroke-width="2"/>'
    return y - 6, line + b, ".tl{stroke-dasharray:1;animation:tl 2.5s ease-out both}@keyframes tl{from{stroke-dashoffset:1}}"


REC = [("Hackathon", "1st place — Infineon “Defend the Kingdom” hackathon", "Real-time strategy solution shipped end-to-end in 24 hours."),
       ("Competitive programming", "700+ problems solved", "On LeetCode, CodeChef and HackerRank."),
       ("Certifications · 2024", "Cloud Computing — NPTEL, IIT Kharagpur", "Plus Prompt Engineering for LLMs, Supervised ML (Coursera) and Generative AI for Everyone (DeepLearning.AI)."),
       ("Applied AI", f"{AI} AI / ML projects", "Agents with guardrails, RAG with citations, voice pipelines and human approval steps.")]


def recognition(w):
    small = w == M
    cols = 1 if small else 2
    pad, gap = 20, 14
    cw, h = (w - 2 * pad - gap * (cols - 1)) / cols, 126
    b = GRAD
    for i, (k, v, d) in enumerate(REC):
        x, y = pad + (i % cols) * (cw + gap), 6 + (i // cols) * (h + gap)
        b += rect(x + .5, y + .5, cw - 1, h - 1, 13, "url(#cg)", LINE) + t(x + 18, y + 28, k.upper(), "m", 10.5, AMBER, extra='letter-spacing=".5"')
        s, y2 = para(x + 18, y + 52, v, cw - 36, "sb", 14.5, 19, TEXT, 2)
        b += s + para(x + 18, y2 + 1, d, cw - 36, "s", 12, 17, DIM, 3)[0]
    return 6 + math.ceil(4 / cols) * (h + gap) + 14, b, ""


def contact(w):
    small = w == M
    pad, size, lead = (20, 27, 33) if small else (28, 36, 43)
    b, y = f'<path d="M0 .5H{w}" stroke="{SOFT}"/>', 62
    for ln in wrap("Let’s build something that has to actually work.", "b", size, w - 2 * pad if small else 440):
        b += t(pad, y, ln, "b", size, TEXT, extra='letter-spacing="-.4"')
        y += lead
    bw = width("email me →", "mb", 13) + 36
    if small:
        b += t(pad, y, MAIL, "m", 13.5, DIM) + rect(pad, y + 20, bw, 40, 9, AMBER) + t(pad + 18, y + 45, "email me →", "mb", 13, "#171200")
        return y + 88, b, ""
    b += rect(w - pad - bw, 60, bw, 42, 9, AMBER) + t(w - pad - 18, 86, "email me →", "mb", 13, "#171200", "end") + t(w - pad, 132, MAIL, "m", 13.5, DIM, "end")
    return max(y - 8, 170), b, ""


def chip(name, label, solid=False):
    """A button in the site's style."""
    face = "mb" if solid else "m"
    w = math.ceil(width(label, face, 12.5)) + 30
    b = rect(.5, .5, w - 1, 37, 9, AMBER if solid else RAISED, None if solid else LINE) + t(w / 2, 23.5, label, face, 12.5, "#171200" if solid else TEXT, "middle")
    save("btn-" + name, w, 38, b, label, alt_bg=None)


# ------------------------------------------------------------------ what goes where
AGENTS = ["switchyard-integration-agent", "marginalia-knowledge-agent", "millwright-field-service-ai", "routeslip-ai-operations"]
TESTING = ["faultline", "driftguard", "rewind", "flakelens"]
DATA = ["wikipedia-streaming", "cdc-lakehouse", "city-air-quality-elt", "docs-search-pipeline"]
DECEMBER = [p["name"] for p in sorted((p for p in P if p.get("drop2")), key=lambda p: p["drop2"])]
FEATURED = [p["name"] for p in sorted((p for p in P if p.get("feat")), key=lambda p: p["feat"])]
assert FEATURED[0] == "olist-delivery-experience-analysis" and len(FEATURED) % 2 == 1 and len(DECEMBER) % 2 == 0
# each project is listed once, under the first field that matches
GROUPS = [("Data Eng", "🛰️", "Data engineering"), ("QA", "🧪", "Testing tools"), ("Fintech", "💳", "Fintech"), ("DevOps", "⚙️", "DevOps"), ("Data/BI", "📊", "Data & BI"),
          ("AI/ML", "🤖", "AI agents, RAG & ML"), ("Full-Stack", "🧱", "Full-stack, backend & automation"), ("Backend", "", ""), ("Automation", "", "")]


def grouped():
    got = {}
    for p in P:
        g = next(g for g, _, _ in GROUPS if g in p["cat"])
        got.setdefault("Full-Stack" if g in ("Backend", "Automation") else g, []).append(p)
    return got


def picture(name, alt):
    return (f'<picture><source media="(max-width: 700px)" srcset="assets/{name}-m.svg"><img src="assets/{name}.svg" width="{W}" align="top" alt="{html.escape(alt)}"></picture>')


def link(name, inner):
    return f'<a href="https://github.com/{USER}/{name}">{inner}</a>'


def card_alt(p):
    return html.escape(f"{plain(p['title'])}: {p['metric']} {plain(p['metricLabel'])}")


def wide_md(n):
    return link(n, picture("card-" + n, f"{plain(BY[n]['title'])}: {BY[n]['metric']} {plain(BY[n]['metricLabel'])}"))


def halves_md(names):
    return "".join(link(n, f'<picture><source media="(max-width: 700px)" srcset="assets/card-{n}-m.svg"><img src="assets/card-{n}.svg" width="{HALF}" align="top" alt="{card_alt(BY[n])}"></picture>') for n in names)


def block(*parts):
    """Images in one paragraph with no spaces between them, so they join into one page."""
    return '<p align="center">' + "".join(parts) + "</p>\n"


def draw_pairs(names, new):
    for a, c in zip(names[::2], names[1::2]):
        h = max(half(BY[a], left=True, draw=False, new=new), half(BY[c], left=False, draw=False, new=new))
        half(BY[a], h, new, True)
        half(BY[c], h, new, False)
        half(BY[a], new=new)
        half(BY[c], new=new)


def table(rows):
    out = ["| Project | What it does | Result | Built with |", "|---|---|---|---|"]
    for p in rows:
        res = f"**{p['metric']}** {plain(p['metricLabel'])}" if p.get("metric") else ""
        live = f" · [live ↗]({p['live']})" if p.get("live") else ""
        text = brief(p, 150).replace("|", "\\|")
        out.append(f"| [{plain(p.get('title') or p['name'])}](https://github.com/{USER}/{p['name']}){live} | {text} | {res} | {', '.join(p['tech'][:5])} |")
    return "\n".join(out)


def readme():
    heads = {k: picture("head-" + k, v) for k, v in HEAD_ALT.items()}
    fields = []
    got = grouped()
    assert sum(map(len, got.values())) == N
    order = sorted((g for g in GROUPS if g[0] in got), key=lambda g: -len(got[g[0]]))
    for g, icon, label in order:
        fields.append(f"<details>\n<summary>{icon} <b>{label}</b> · {len(got[g])}</summary>\n<br>\n\n{table(got[g])}\n\n</details>")
    tpl = (ROOT / "README.template.md").read_text(encoding="utf-8")
    btn = lambda n, href, alt: f'<a href="{href}"><img src="assets/btn-{n}.svg" height="38" alt="{alt}"></a>'
    fill = {
        "HERO": block(f'<a href="{SITE}">' + picture("hero", "Ratneshwar Pandey, AI/ML and full-stack engineer. I ship AI systems that show their work: agents with guardrails, RAG with citations, apps that can’t oversell. Open to full-time roles.") + "</a>"),
        "BUTTONS": '<p align="center">\n  ' + "\n  ".join([btn("site", SITE, "Open the interactive portfolio"), btn("new", "#new", "Just shipped"), btn("featured", "#featured", "Featured"), btn("projects", "#projects", f"All {N} projects"),
                                                           btn("stack", "#stack", "Stack"), btn("experience", "#experience", "Experience"), btn("contact", "#contact", "Contact")]) + "\n</p>",
        "AGENTS": block(heads["new"], wide_md(AGENTS[0]), halves_md(AGENTS[1:3]), wide_md(AGENTS[3])),
        "TESTING": block(heads["testing"], halves_md(TESTING)),
        "DATA": block(heads["data"], halves_md(DATA)),
        "DECEMBER": block(halves_md(DECEMBER)),
        "FEATURED": block(heads["featured"], wide_md(FEATURED[0]), halves_md(FEATURED[1:])),
        "PROJECTS": block(heads["projects"]), "FIELDS": "\n\n".join(fields),
        "GUESS": block(heads["guess"]),
        "STACK": block(heads["stack"], picture("stack", "Languages and tools, counted across all projects: " + ", ".join(f"{k} {v}" for k, v in LANGS.most_common()))),
        "EXPERIENCE": block(heads["experience"], picture("timeline", "Now: open to full-time roles. Jan to Jul 2026: Software Engineer Intern at KPMG. Sep 2022 to Jul 2026: B.Tech CSE, Lovely Professional University, CGPA 7.98/10.")),
        "RECOGNITION": block(heads["recognition"], picture("recognition", "1st place, Infineon hackathon. 700+ competitive programming problems. NPTEL Cloud Computing, IIT Kharagpur, and three AI certifications.")),
        "CONTACT": block(f'<a href="mailto:{MAIL}?subject=Role%20opportunity">' + picture("contact", f"Let’s build something that has to actually work. Email {MAIL}") + "</a>"),
        "LINKS": '<p align="center">\n  ' + "\n  ".join([btn("site2", SITE, "Interactive portfolio"), btn("linkedin", LINKEDIN, "LinkedIn"), btn("top", "#top", "Back to top")]) + "\n</p>",
        "SITE": SITE, "N": str(N),
    }
    for k, v in fill.items():
        tpl = tpl.replace("{{" + k + "}}", v)
    assert "{{" not in tpl
    (ROOT / "README.md").write_text(tpl, encoding="utf-8")


HEADS = {
    "new": ("01 / just shipped", "Four AI agents that stop and ask first", "They read, look up and prepare the work. A person decides before anything is sent, booked or changed."),
    "testing": ("testing tools", "Four tools that catch bugs before users do", "Small Python tools with one job each. All run from one command, in CI or in Docker."),
    "data": ("data pipelines", "Four pipelines that prove their numbers", "Streaming, change data capture, ELT and search indexing, each measured and open about what broke."),
    "featured": ("02 / featured", "Start here: nine projects, nine results I can defend", ""),
    "projects": ("03 / projects", f"All {N} projects, by field", "Open a field below. On the portfolio you can search and filter them."),
    "guess": ("your turn", "Guess the result", "Five real questions from my repos. Make a guess, then click to check."),
    "stack": ("04 / stack", f"Language footprint across those {N} projects", ""),
    "experience": ("05 / experience", "Timeline", ""),
    "recognition": ("06 / recognition", "Recognition & proof points", ""),
}
HEAD_ALT = {k: f"{v[1]}. {v[2]}".strip() for k, v in HEADS.items()}

if __name__ == "__main__":
    for old in OUT.glob("*.svg"):
        old.unlink()
    both(hero, "hero", "Ratneshwar Pandey: I ship AI systems that show their work")
    for key, (num, title, note) in HEADS.items():
        both(head, "head-" + key, title, num=num, text=title, note=note)
    wide(BY[AGENTS[0]], True)
    draw_pairs(AGENTS[1:3], True)
    wide(BY[AGENTS[3]], True)
    draw_pairs(TESTING + DATA, True)
    draw_pairs(DECEMBER, False)
    wide(BY[FEATURED[0]])
    draw_pairs(FEATURED[1:], False)
    both(stack, "stack", "Languages and tools across all projects")
    both(timeline, "timeline", "Experience")
    both(recognition, "recognition", "Recognition")
    both(contact, "contact", "Contact")
    for n, label, solid in [("site", "live portfolio →", True), ("new", "just shipped", False), ("featured", "featured", False), ("projects", f"all {N} projects", False), ("stack", "stack", False),
                            ("experience", "experience", False), ("contact", "contact", False), ("site2", "interactive portfolio ↗", False), ("linkedin", "linkedin ↗", False), ("top", "back to top", False)]:
        chip(n, label, solid)
    readme()
    files = list(OUT.glob("*.svg"))
    print(len(files), "graphics,", sum(f.stat().st_size for f in files) // 1024, "KB")
