"""Generates the SVG visuals used by README.md. Run: python assets/generate.py"""
import os, html
OUT = os.path.dirname(os.path.abspath(__file__))
FONT = "'Segoe UI', 'Inter', -apple-system, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', Consolas, monospace"
BG, PANEL, LINE = "#0d1117", "#161b22", "#30363d"
A, B, C = "#7aa2f7", "#bb9af7", "#2ac3de"

def w(name, s):
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(s)

def esc(t): return html.escape(t, quote=True)

# ---------- HERO ----------
dots = "".join(
    f'<circle cx="{(i*97)%1000}" cy="{(i*53)%260+10}" r="{1+i%3*0.6}" fill="#fff" opacity="0.5">'
    f'<animate attributeName="opacity" values="0.1;0.8;0.1" dur="{3+i%5}s" begin="{i%7*0.4}s" repeatCount="indefinite"/></circle>'
    for i in range(45))
w("hero.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 280" width="1000" height="280">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b1020"/><stop offset="0.5" stop-color="#1a1440"/><stop offset="1" stop-color="#0a2a3a"/></linearGradient>
<linearGradient id="tx" x1="0" x2="1"><stop offset="0" stop-color="{A}"/><stop offset="0.5" stop-color="{B}"/><stop offset="1" stop-color="{C}"/></linearGradient>
<radialGradient id="g1"><stop offset="0" stop-color="{B}" stop-opacity="0.45"/><stop offset="1" stop-color="{B}" stop-opacity="0"/></radialGradient>
<radialGradient id="g2"><stop offset="0" stop-color="{C}" stop-opacity="0.4"/><stop offset="1" stop-color="{C}" stop-opacity="0"/></radialGradient>
<clipPath id="r"><rect width="1000" height="280" rx="18"/></clipPath>
</defs>
<g clip-path="url(#r)">
<rect width="1000" height="280" fill="url(#bg)"/>
<circle r="220" fill="url(#g1)"><animate attributeName="cx" values="150;300;150" dur="12s" repeatCount="indefinite"/><animate attributeName="cy" values="60;180;60" dur="12s" repeatCount="indefinite"/></circle>
<circle r="240" fill="url(#g2)"><animate attributeName="cx" values="850;700;850" dur="14s" repeatCount="indefinite"/><animate attributeName="cy" values="220;80;220" dur="14s" repeatCount="indefinite"/></circle>
{dots}
<text x="500" y="125" text-anchor="middle" font-family="{FONT}" font-size="68" font-weight="800" fill="url(#tx)">Aryan Raj</text>
<text x="500" y="168" text-anchor="middle" font-family="{FONT}" font-size="22" fill="#c9d1d9" letter-spacing="1">AI Systems · Agents · Machine Learning · Data</text>
<text x="500" y="208" text-anchor="middle" font-family="{MONO}" font-size="16" fill="{C}">&gt; building reliable, cost-aware, safe LLM infrastructure<tspan>_<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></tspan></text>
<text x="500" y="244" text-anchor="middle" font-family="{FONT}" font-size="14" fill="#8b949e">MISN Lab, IIT Delhi  ·  New Delhi, India</text>
</g>
<rect x="1" y="1" width="998" height="278" rx="18" fill="none" stroke="{LINE}" stroke-width="2"/>
</svg>''')

# ---------- TERMINAL ----------
lines = [
 ("whoami", "aryan  # AI / ML engineer @ MISN Lab, IIT Delhi"),
 ("cat focus.txt", "agent reliability · LLM gateways · RAG · GNNs on EHR data"),
 ("ls ~/projects --recent", "COALAI  Tripwire  ECHO  OpsPilot  groundwork-mcp"),
 ("echo $CURRENTLY", "chaos-testing multi-agent pipelines & cutting LLM costs"),
]
y = 92; body = ""
for i,(cmd,out) in enumerate(lines):
    d = i*1.6
    body += f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" dur="0.3s" begin="{d}s" fill="freeze"/>'
    body += f'<text x="30" y="{y}" font-family="{MONO}" font-size="16"><tspan fill="#7ee787">aryan@github</tspan><tspan fill="#8b949e">:</tspan><tspan fill="{A}">~</tspan><tspan fill="#8b949e">$ </tspan><tspan fill="#e6edf3">{esc(cmd)}</tspan></text>'
    body += f'<text x="30" y="{y+24}" font-family="{MONO}" font-size="15" fill="#a5b3c2">{esc(out)}</text></g>'
    y += 62
w("terminal.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 340" width="1000" height="340">
<rect x="1" y="1" width="998" height="338" rx="14" fill="{BG}" stroke="{LINE}" stroke-width="2"/>
<path d="M1 15a14 14 0 0 1 14-14h970a14 14 0 0 1 14 14v26H1z" fill="{PANEL}"/>
<circle cx="26" cy="21" r="6" fill="#ff5f56"/><circle cx="48" cy="21" r="6" fill="#ffbd2e"/><circle cx="70" cy="21" r="6" fill="#27c93f"/>
<text x="500" y="26" text-anchor="middle" font-family="{MONO}" font-size="13" fill="#8b949e">aryan — zsh</text>
{body}
</svg>''')

# ---------- PROJECT CARDS ----------
def card(name, title, tag, desc, stack, c1, c2, icon):
    wrap = []
    words, cur = desc.split(), ""
    for wd in words:
        if len(cur)+len(wd)+1 > 78: wrap.append(cur); cur = wd
        else: cur = (cur+" "+wd).strip()
    wrap.append(cur)
    dl = "".join(f'<text x="40" y="{118+i*24}" font-family="{FONT}" font-size="16" fill="#c9d1d9">{esc(l)}</text>' for i,l in enumerate(wrap))
    chips, x = "", 40
    for s in stack:
        wd = 14+len(s)*8.2
        chips += f'<rect x="{x}" y="196" width="{wd}" height="28" rx="14" fill="{c1}" fill-opacity="0.15" stroke="{c1}" stroke-opacity="0.6"/><text x="{x+wd/2}" y="215" text-anchor="middle" font-family="{MONO}" font-size="12.5" fill="{c1}">{esc(s)}</text>'
        x += wd+10
    w(f"project-{name}.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 250" width="1000" height="250">
<defs><linearGradient id="a" x1="0" x2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PANEL}"/><stop offset="1" stop-color="{BG}"/></linearGradient></defs>
<rect x="1" y="1" width="998" height="248" rx="16" fill="url(#b)" stroke="{LINE}" stroke-width="2"/>
<rect x="1" y="1" width="8" height="248" rx="4" fill="url(#a)"/>
<text x="40" y="62" font-family="{FONT}" font-size="34" font-weight="800" fill="url(#a)">{esc(title)}</text>
<rect x="{40+len(title)*20+20}" y="38" width="{len(tag)*9+24}" height="30" rx="15" fill="url(#a)" fill-opacity="0.2" stroke="{c1}" stroke-opacity="0.5"/>
<text x="{40+len(title)*20+32}" y="58" font-family="{MONO}" font-size="13" fill="{c1}">{esc(tag)}</text>
<text x="40" y="92" font-family="{MONO}" font-size="12" fill="#8b949e">ARYANRAJ1121 / {esc(name if name!="groundwork" else "groundwork-mcp")}</text>
{dl}{chips}
<text x="945" y="150" text-anchor="end" font-size="90" opacity="0.9">{icon}</text>
<rect x="0" y="244" width="1000" height="4" fill="url(#a)"><animate attributeName="width" values="0;1000;0" dur="6s" repeatCount="indefinite"/></rect>
</svg>''')

card("coalai","COALAI","LLM gateway","One OpenAI-compatible endpoint in front of every model, with budgets, allowlists, failover and an audit trail. Cost-aware AI infrastructure for teams.",["Python","FastAPI","Routing","Budgets"],"#7aa2f7","#2ac3de","🪙")
card("tripwire","Tripwire","chaos testing","Chaos-testing harness for multi-agent LLM pipelines. Injects provider outages and budget exhaustion into a live 5-agent clinical RAG system and checks whether it fails safely or silently.",["Python","Multi-agent","RAG","CI"],"#f7768e","#ff9e64","🪤")
card("opspilot","OpsPilot","incident response","Provenance-aware multi-agent incident response. Investigates events, plans safe actions, resists prompt injection and escalates uncertain cases behind deterministic gates.",["Python","LangGraph","Agents","Safety"],"#bb9af7","#7aa2f7","🛰️")
card("echo","ECHO","algorithmic antitrust","Simulation and detection lab for tacit collusion between AI pricing agents in repeated Bertrand oligopolies. Five agents, zero communication, prices still converge.",["Python","FastAPI","RL","Simulation"],"#9ece6a","#2ac3de","🔬")
card("groundwork","groundwork-mcp","MCP server","MCP server that clones, parses and indexes any GitHub repo into a citation-grounded knowledge base. Fully local, zero cost, no cloud dependencies.",["Python","MCP","Code search","Local-first"],"#e0af68","#f7768e","🧭")

# ---------- FOOTER ----------
w("footer.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 120" width="1000" height="120">
<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{A}"/><stop offset="0.5" stop-color="{B}"/><stop offset="1" stop-color="{C}"/></linearGradient>
<linearGradient id="w" x1="0" x2="1"><stop offset="0" stop-color="{A}" stop-opacity="0"/><stop offset="0.5" stop-color="{B}" stop-opacity="0.6"/><stop offset="1" stop-color="{C}" stop-opacity="0"/></linearGradient></defs>
<path d="M0 70 Q125 20 250 70 T500 70 T750 70 T1000 70 V120 H0Z" fill="url(#w)"><animateTransform attributeName="transform" type="translate" values="0 0;-250 0;0 0" dur="10s" repeatCount="indefinite"/></path>
<text x="500" y="58" text-anchor="middle" font-family="{FONT}" font-size="22" font-weight="700" fill="url(#g)">Thanks for stopping by ✦</text>
<text x="500" y="88" text-anchor="middle" font-family="{FONT}" font-size="14" fill="#8b949e">Open to talk about agents, reliability, and building AI systems that fail safely.</text>
</svg>''')
print("ok")
