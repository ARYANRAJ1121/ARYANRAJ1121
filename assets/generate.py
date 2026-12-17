"""Generates the static SVG visuals used by README.md. Run: python assets/generate.py
(stats.svg and creature.svg are data-driven and built daily by assets/stats.py)"""
import os, html, math, base64, random
OUT = os.path.dirname(os.path.abspath(__file__))
SANS = "-apple-system, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Consolas, 'Liberation Mono', monospace"
BG, PANEL, PANEL2, LINE, TEXT, MUTED = "#0d1117", "#161b22", "#1c2128", "#30363d", "#e6edf3", "#8b949e"
BLUE, GREEN, RED, AMBER, PURPLE = "#58a6ff", "#3fb950", "#f85149", "#e3b341", "#a371f7"


def w(n, s):
    open(os.path.join(OUT, n), "w", encoding="utf-8").write(s)


def esc(t):
    return html.escape(t, quote=True)


def wrap(text, n):
    out, cur = [], ""
    for wd in text.split():
        if len(cur) + len(wd) + 1 > n:
            out.append(cur)
            cur = wd
        else:
            cur = (cur + " " + wd).strip()
    out.append(cur)
    return out


DOTS = '<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1" fill="#fff" fill-opacity="0.05"/></pattern>'


# =============== HERO ===============
def hero():
    ny, xs = 376, [130, 315, 500, 685, 870]
    labels = ["ingest", "plan", "retrieve", "verify", "answer"]
    s = ""
    for a, b in zip(xs, xs[1:]):
        s += f'<line x1="{a+24}" y1="{ny}" x2="{b-24}" y2="{ny}" stroke="{LINE}" stroke-width="2"/>'
    arc = f"M{xs[1]},{ny-24} C{xs[1]+80},{ny-84} {xs[3]-80},{ny-84} {xs[3]},{ny-24}"
    s += f'<path d="{arc}" fill="none" stroke="{GREEN}" stroke-width="2" stroke-dasharray="5 6" opacity="0"><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.40;0.43;0.80;0.83;1" dur="10s" repeatCount="indefinite"/></path>'
    s += f'<text x="500" y="{ny-72}" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{GREEN}" opacity="0">fallback engaged · failed safe<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.50;0.54;0.80;0.83;1" dur="10s" repeatCount="indefinite"/></text>'
    s += f'<text x="500" y="{ny+54}" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{RED}" opacity="0">fault injected: provider outage<animate attributeName="opacity" values="0;0;1;0.4;1;0.4;1;0;0" keyTimes="0;0.32;0.34;0.4;0.46;0.52;0.6;0.78;1" dur="10s" repeatCount="indefinite"/></text>'
    for i, (x, lb) in enumerate(zip(xs, labels)):
        anim = f'<animate attributeName="stroke" values="{LINE};{LINE};{RED};{RED};{LINE};{LINE}" keyTimes="0;0.31;0.33;0.76;0.80;1" dur="10s" repeatCount="indefinite"/><animate attributeName="fill" values="{PANEL};{PANEL};#3d1418;#3d1418;{PANEL};{PANEL}" keyTimes="0;0.31;0.33;0.76;0.80;1" dur="10s" repeatCount="indefinite"/>' if i == 2 else ""
        s += f'<rect x="{x-24}" y="{ny-24}" width="48" height="48" rx="12" fill="{PANEL}" stroke="{LINE}" stroke-width="2">{anim}</rect>'
        s += f'<text x="{x}" y="{ny+5}" text-anchor="middle" font-family="{MONO}" font-size="14" font-weight="700" fill="{TEXT}">A{i+1}</text>'
        if i != 2:
            s += f'<text x="{x}" y="{ny+46}" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="1" fill="{MUTED}">{lb}</text>'
    s += f'<rect x="{xs[2]-24}" y="{ny-24}" width="48" height="48" rx="12" fill="none" stroke="{RED}" stroke-width="2" opacity="0"><animate attributeName="opacity" values="0;0;0.9;0;0" keyTimes="0;0.32;0.34;0.45;1" dur="10s" repeatCount="indefinite"/><animateTransform attributeName="transform" type="scale" values="1;1;1.9;1.9" keyTimes="0;0.32;0.45;1" dur="10s" repeatCount="indefinite" additive="sum"/></rect>'.replace('<animateTransform attributeName="transform" type="scale" values="1;1;1.9;1.9" keyTimes="0;0.32;0.45;1" dur="10s" repeatCount="indefinite" additive="sum"/>', '')
    s += f'<circle r="5" fill="{BLUE}"><animateMotion dur="10s" repeatCount="indefinite" path="M{xs[0]+24},{ny} L{xs[2]-24},{ny}" keyPoints="0;0;1;1" keyTimes="0;0.02;0.31;1" calcMode="linear"/><animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;0.02;0.31;0.32;1" dur="10s" repeatCount="indefinite"/></circle>'
    pb = f"M{xs[1]},{ny-24} C{xs[1]+80},{ny-84} {xs[3]-80},{ny-84} {xs[3]},{ny-24} L{xs[3]},{ny} L{xs[4]-24},{ny}"
    s += f'<circle r="5" fill="{GREEN}" opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="{pb}" keyPoints="0;0;1;1" keyTimes="0;0.43;0.78;1" calcMode="linear"/><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.43;0.45;0.78;0.80;1" dur="10s" repeatCount="indefinite"/></circle>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 470" width="1000" height="470">
<defs>{DOTS}<radialGradient id="g1" cx="0.12" cy="0.05" r="0.7"><stop offset="0" stop-color="{BLUE}" stop-opacity="0.16"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
<clipPath id="c"><rect x="1" y="1" width="998" height="468" rx="14"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="1000" height="470" fill="{BG}"/><rect width="1000" height="470" fill="url(#dots)"/><rect width="1000" height="470" fill="url(#g1)"/>
<circle cx="52" cy="54" r="5" fill="{GREEN}"><animate attributeName="opacity" values="1;0.3;1" dur="1.6s" repeatCount="indefinite"/></circle>
<text x="68" y="59" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{MUTED}">chaos run 1121 · 5 agents · live</text>
<text x="48" y="168" font-family="{SANS}" font-size="92" font-weight="800" letter-spacing="-3" fill="{TEXT}">Aryan Raj</text>
<text x="52" y="212" font-family="{SANS}" font-size="25" fill="#c9d1d9">I build AI systems, then I try to break them.</text>
<text x="52" y="242" font-family="{SANS}" font-size="15" fill="{MUTED}">LLM infrastructure · agent reliability · machine learning   |   MISN Lab, IIT Delhi   |   New Delhi</text>
{s}</g>
<rect x="1" y="1" width="998" height="468" rx="14" fill="none" stroke="{LINE}" stroke-width="2"/></svg>'''


w("hero.svg", hero())


# =============== CONSOLE ===============
def ecg(x0, x1, y, beats):
    d, step = f"M{x0},{y}", (x1 - x0) / beats
    for i in range(beats):
        bx = x0 + i * step
        d += f" L{bx+step*0.25:.1f},{y} l6,-8 l6,30 l6,-48 l6,34 l6,-8 L{bx+step:.1f},{y}"
    return d


def typed(lines, x, y0, dy, D, size=15, cw=9.0):
    body, defs = "", ""
    n = len(lines)
    for i, (p, t, col, pc) in enumerate(lines):
        y = y0 + i * dy
        full = len(p) + len(t)
        st = 0.04 + i * (0.8 / n)
        en = st + min(0.09, full * 0.0016)
        defs += f'<clipPath id="k{x}{y0}{i}"><rect x="{x}" y="{y-20}" width="0" height="28"><animate attributeName="width" values="0;0;{full*cw+8:.0f};{full*cw+8:.0f};0" keyTimes="0;{st:.3f};{en:.3f};0.96;1" dur="{D}s" repeatCount="indefinite"/></rect></clipPath>'
        body += f'<g clip-path="url(#k{x}{y0}{i})"><text x="{x}" y="{y}" xml:space="preserve" font-family="{MONO}" font-size="{size}"><tspan fill="{pc}">{esc(p)}</tspan><tspan fill="{col}">{esc(t)}</tspan></text></g>'
    return defs, body


def console():
    L = [("$ ", "tripwire run --inject provider_outage --agents 5", TEXT, AMBER),
         ("  ▸ ", "gateway ............ DOWN (injected)", "#c9d1d9", MUTED),
         ("  ▸ ", "circuit breaker .... OPENED", "#c9d1d9", MUTED),
         ("  ▸ ", "fallback model ..... ENGAGED", "#c9d1d9", MUTED),
         ("  ▸ ", "budget cap ......... HELD", "#c9d1d9", MUTED),
         ("✓ ", "verdict: FAILED SAFE", GREEN, GREEN),
         ("$ ", 'git commit -m "break it first, then ship it"', TEXT, AMBER)]
    defs, body = typed(L, 30, 100, 34, 18)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 360" width="1000" height="360">
<defs>{defs}</defs>
<rect x="1" y="1" width="998" height="358" rx="12" fill="{BG}" stroke="{LINE}" stroke-width="2"/>
<path d="M1 13a12 12 0 0 1 12-12h974a12 12 0 0 1 12 12v32H1z" fill="{PANEL}"/><line x1="1" y1="45" x2="999" y2="45" stroke="{LINE}"/>
<circle cx="28" cy="23" r="6.5" fill="#ff5f56"/><circle cx="50" cy="23" r="6.5" fill="#ffbd2e"/><circle cx="72" cy="23" r="6.5" fill="#27c93f"/>
<text x="500" y="28" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{MUTED}">aryan — how-i-work.sh</text>
{body}
<rect x="30" y="316" width="10" height="18" fill="{TEXT}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect></svg>'''


w("console.svg", console())


# =============== PROJECT CARDS ===============
def b64(name):
    return base64.b64encode(open(os.path.join(OUT, "shots", name), "rb").read()).decode()


def window(kind, c, content):
    """440x309 browser frame at (0,0). kind label is the URL pill text."""
    return f'''<g><rect x="0.5" y="0.5" width="439" height="308" rx="12" fill="{BG}" stroke="{LINE}"/>
<clipPath id="wc{abs(hash(kind))%100000}"><rect x="1" y="1" width="438" height="307" rx="11"/></clipPath>
<g clip-path="url(#wc{abs(hash(kind))%100000})"><rect x="0" y="0" width="440" height="34" fill="{PANEL}"/><line x1="0" y1="34" x2="440" y2="34" stroke="{LINE}"/>
<circle cx="18" cy="17" r="5.5" fill="#ff5f56"/><circle cx="36" cy="17" r="5.5" fill="#ffbd2e"/><circle cx="54" cy="17" r="5.5" fill="#27c93f"/>
<rect x="84" y="7" width="272" height="20" rx="10" fill="{BG}"/><text x="220" y="21" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{MUTED}">{esc(kind)}</text>
<g transform="translate(0,34)">{content}</g>
<rect x="-200" y="0" width="90" height="309" fill="#fff" opacity="0.06" transform="skewX(-20)"><animate attributeName="x" values="-200;620;620" keyTimes="0;0.35;1" dur="7s" repeatCount="indefinite"/></rect></g></g>'''


def img_content(name):
    return f'<image href="data:image/jpeg;base64,{b64(name)}" x="0" y="0" width="440" height="275" preserveAspectRatio="xMidYMid slice"/>'


def term_content(lines, title):
    defs, body = typed([(p, t, col, pc) for p, t, col, pc in lines], 16, 36, 29, 14, size=12.5, cw=7.55)
    return f'<defs>{defs}</defs><rect width="440" height="275" fill="{BG}"/><text x="16" y="18" font-family="{MONO}" font-size="10.5" letter-spacing="2" fill="{MUTED}">{esc(title)}</text>{body}'


OPS = [("> ", "alert received (Slack)", TEXT, AMBER),
       ("  ▸ ", "investigate .... evidence gathered", "#c9d1d9", MUTED),
       ("  ▸ ", "plan ........... 3 candidate actions", "#c9d1d9", MUTED),
       ("  ✓ ", "provenance ..... cites real tool outputs", GREEN, GREEN),
       ("  ✓ ", "policy ......... tier checked", GREEN, GREEN),
       ("  ! ", "confidence ..... below threshold", AMBER, AMBER),
       ("  ▸ ", "route .......... HUMAN APPROVAL", TEXT, PURPLE),
       ("> ", "approved in Slack. executing (dry-run)", TEXT, AMBER)]
GW = [("> ", 'ingest_repo("owner/repo")', TEXT, BLUE),
      ("  ▸ ", "cloned · parsed · indexed", "#c9d1d9", MUTED),
      ("> ", 'query_symbols(name="AuthMiddleware")', TEXT, BLUE),
      ("  ▸ ", "src/auth.py:42  class AuthMiddleware", "#c9d1d9", MUTED),
      ("> ", "get_call_graph(symbol)", TEXT, BLUE),
      ("  ▸ ", "12 callers · 3 callees", "#c9d1d9", MUTED),
      ("> ", 'search_code("rate limit")', TEXT, BLUE),
      ("  ✓ ", "answer with file:line citations", GREEN, GREEN)]

CARDS = [
    ("01", "coalai", "COALAI", "LLM GATEWAY", "One OpenAI-compatible endpoint in front of every model, with the controls a team needs.",
     ["Per-tenant keys, budgets and model allowlists", "Automatic fallback when a provider fails", "Cost tracking and an audit trail on every request"],
     ["Python", "FastAPI", "PostgreSQL", "Redis"], AMBER, "coalai-site.vercel.app", lambda: img_content("coalai.jpg")),
    ("02", "tripwire", "Tripwire", "CHAOS TESTING", "A harness that breaks multi-agent LLM pipelines on purpose and measures how they fail.",
     ["Runs a real 5-agent clinical RAG pipeline", "Kills the provider, drains the budget, cuts the network", "Finds failures that look fine but are wrong"],
     ["Python", "Multi-agent", "RAG", "CI"], RED, "github.com/ARYANRAJ1121/Tripwire", lambda: img_content("tripwire.jpg")),
    ("03", "opspilot", "OpsPilot", "INCIDENT RESPONSE", "Agentic incident response: alert in, gated remediation out. The LLM suggests, code decides.",
     ["Provenance, policy and confidence gates, no LLM", "Resists prompt injection from alert text", "Human approval via Slack, web UI or CLI"],
     ["Python", "LangGraph", "FastAPI", "Slack"], PURPLE, "opspilot · incident #1121", lambda: term_content(OPS, "OPSPILOT · EXAMPLE RUN")),
    ("04", "echo", "ECHO", "ALGORITHMIC ANTITRUST", "Simulation lab for tacit collusion between autonomous AI pricing agents.",
     ["Five agents set prices with zero communication", "Heuristic, Q-learning, DQN and LLM agents on real data", "Collusion index plus antitrust policy tests"],
     ["Python", "FastAPI", "WebSocket", "RL"], GREEN, "echo-green-pi.vercel.app", lambda: img_content("echo.jpg")),
    ("05", "groundwork", "groundwork-mcp", "MCP SERVER", "Turns any GitHub repo into a local, citation-grounded knowledge base for your agent.",
     ["Clones, parses and indexes the repo locally", "Symbols, call graph and import edges", "Zero cost, no cloud dependencies"],
     ["Python", "MCP", "Code search", "Local-first"], BLUE, "mcp · groundwork", lambda: term_content(GW, "GROUNDWORK · EXAMPLE SESSION")),
]


def card(idx, name, title, tag, sub, bullets, stack, c, url, content):
    sl = wrap(sub, 40)
    sd = "".join(f'<text x="48" y="{176+i*26}" font-family="{SANS}" font-size="18" fill="{MUTED}">{esc(l)}</text>' for i, l in enumerate(sl))
    by = 176 + len(sl) * 26 + 26
    bl = "".join(f'<circle cx="54" cy="{by+i*29-5}" r="4.5" fill="{c}"/><text x="70" y="{by+i*29}" font-family="{SANS}" font-size="15.5" fill="#c9d1d9">{esc(t)}</text>' for i, t in enumerate(bullets))
    chips, x, y = "", 48, 352
    for sname in stack:
        wd = 28 + len(sname) * 8.1
        chips += f'<rect x="{x}" y="{y}" width="{wd}" height="32" rx="16" fill="{PANEL2}" stroke="{LINE}"/><text x="{x+wd/2}" y="{y+21}" text-anchor="middle" font-family="{SANS}" font-size="14" fill="#c9d1d9">{esc(sname)}</text>'
        x += wd + 8
    w(f"project-{name}.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 420" width="1000" height="420">
<defs>{DOTS}<radialGradient id="gw" cx="0.92" cy="0.12" r="0.7"><stop offset="0" stop-color="{c}" stop-opacity="0.18"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>
<clipPath id="cc"><rect x="1" y="1" width="998" height="418" rx="16"/></clipPath></defs>
<g clip-path="url(#cc)"><rect width="1000" height="420" fill="{PANEL}"/><rect width="1000" height="420" fill="url(#dots)"/><rect width="1000" height="420" fill="url(#gw)"/></g>
<rect x="1" y="1" width="998" height="418" rx="16" fill="none" stroke="{LINE}" stroke-width="2"/>
<text x="48" y="84" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{c}">{idx}  ·  {esc(tag)}</text>
<text x="46" y="140" font-family="{SANS}" font-size="46" font-weight="800" letter-spacing="-1" fill="{TEXT}">{esc(title)}</text>
{sd}{bl}{chips}
<g transform="translate(520,56)">{window(url, c, content())}</g></svg>''')


for cd in CARDS:
    card(*cd)

# =============== MINI CARDS ===============
minis = [("battery", "Battery Diagnostics", "NASA PCOE DATASET", "LSTM for charge, XGBoost for health, LSTM for remaining life.", AMBER),
         ("risk", "Risk Intelligence Engine", "FINTECH ML", "Credit default prediction, anomaly detection and dashboards.", RED),
         ("gnn", "LLM × GNN on EHR", "MISN LAB, IIT DELHI", "Graph networks and language models over patient records.", PURPLE),
         ("supply", "Supply-Chain Intelligence", "FORECASTING", "Demand forecasting and cost optimisation for manufacturing.", GREEN),
         ("f1", "F1 Replay + Predictor", "FASTF1", "Telemetry race replay and a 2025 season results model.", BLUE),
         ("retention", "Retention and Churn Lab", "A/B TESTING", "Olist and EdTech retention, statistical tests, experiments.", AMBER)]
for n, t, tag, d, c in minis:
    ls = wrap(d, 46)
    pts = " ".join(f"{340+i*7.5},{86-(math.sin(i*0.55+len(n))*13+i*0.9):.1f}" for i in range(20))
    w(f"mini-{n}.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 490 136" width="490" height="136">
<rect x="1" y="1" width="488" height="134" rx="12" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>
<text x="24" y="36" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{c}">{esc(tag)}</text>
<text x="24" y="66" font-family="{SANS}" font-size="21" font-weight="700" fill="{TEXT}">{esc(t)}</text>
{"".join(f'<text x="24" y="{94+i*20}" font-family="{SANS}" font-size="13.5" fill="{MUTED}">{esc(l)}</text>' for i, l in enumerate(ls))}
<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"><animate attributeName="stroke-dashoffset" values="1;0;0;1" keyTimes="0;0.5;0.9;1" dur="5s" repeatCount="indefinite"/></polyline></svg>''')


# =============== ORBIT STACK ===============
def orbit():
    cx, cy = 500, 255
    rings = [(90, ["Python", "SQL", "Java", "JavaScript"], 48, 1, BLUE),
             (160, ["LLMs", "RAG", "MCP", "LangGraph", "Agents"], 72, -1, GREEN),
             (228, ["PyTorch", "GNNs", "FastAPI", "PostgreSQL", "XGBoost", "scikit-learn", "Pandas"], 100, 1, MUTED)]
    s = ""
    for r, items, dur, d, col in rings:
        s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-opacity="0.35" stroke-dasharray="3 7"/>'
    for r, items, dur, d, col in rings:
        fr, to = (0, 360) if d == 1 else (360, 0)
        g = f'<g><animateTransform attributeName="transform" type="rotate" from="{fr} {cx} {cy}" to="{to} {cx} {cy}" dur="{dur}s" repeatCount="indefinite"/>'
        for i, it in enumerate(items):
            a = 2 * math.pi * i / len(items) - math.pi / 2
            x, y = cx + r * math.cos(a), cy + r * math.sin(a)
            wd = 26 + len(it) * 8.2
            cf, ct = (0, -360) if d == 1 else (0, 360)
            g += (f'<g transform="translate({x:.1f},{y:.1f})"><g><animateTransform attributeName="transform" type="rotate" from="{cf}" to="{ct}" dur="{dur}s" repeatCount="indefinite"/>'
                  f'<rect x="{-wd/2}" y="-15" width="{wd}" height="30" rx="15" fill="{PANEL2}" stroke="{LINE}"/><text y="5" text-anchor="middle" font-family="{SANS}" font-size="13.5" fill="{TEXT}">{esc(it)}</text></g></g>')
        s += g + '</g>'
    s += (f'<circle cx="{cx}" cy="{cy}" r="44" fill="{PANEL}" stroke="{BLUE}" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="44" fill="none" stroke="{BLUE}"><animate attributeName="r" values="44;68;44" dur="4s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.6;0;0.6" dur="4s" repeatCount="indefinite"/></circle>'
          f'<text x="{cx}" y="{cy+9}" text-anchor="middle" font-family="{SANS}" font-size="26" font-weight="800" fill="{TEXT}">AR</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 510" width="1000" height="510">
<defs>{DOTS}</defs><rect x="1" y="1" width="998" height="508" rx="14" fill="{BG}" stroke="{LINE}" stroke-width="2"/><rect x="1" y="1" width="998" height="508" rx="14" fill="url(#dots)"/>{s}</svg>'''


w("stack.svg", orbit())

# =============== HEADINGS ===============
for n, t in [("h-about", "About"), ("h-work", "Selected work"), ("h-companion", "Companion"), ("h-more", "More experiments"), ("h-stack", "Toolkit"), ("h-activity", "Activity")]:
    tw = len(t) * 17
    w(f"{n}.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 64" width="1000" height="64">
<text x="2" y="40" font-family="{SANS}" font-size="30" font-weight="700" fill="{TEXT}">{t}</text>
<line x1="{tw+26}" y1="30" x2="1000" y2="30" stroke="{LINE}"/></svg>''')

# =============== FOOTER ===============
w("footer.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 130" width="1000" height="130">
<defs><linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="{GREEN}" stop-opacity="0"/><stop offset="0.5" stop-color="{GREEN}"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></linearGradient></defs>
<path d="{ecg(60,940,34,9)}" fill="none" stroke="url(#l)" stroke-width="2" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"><animate attributeName="stroke-dashoffset" values="1;0;0;1" keyTimes="0;0.6;0.9;1" dur="6s" repeatCount="indefinite"/></path>
<text x="500" y="92" text-anchor="middle" font-family="{SANS}" font-size="17" fill="{MUTED}">Reliable systems are the ones you have already tried to break.</text></svg>''')
print("ok")
