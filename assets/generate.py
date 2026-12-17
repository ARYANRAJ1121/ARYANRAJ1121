"""Generates the SVG visuals used by README.md. Run: python assets/generate.py"""
import os, html, math
OUT = os.path.dirname(os.path.abspath(__file__))
SERIF = "Georgia, 'Playfair Display', 'Times New Roman', serif"
SANS = "'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
MONO = "'SF Mono', 'JetBrains Mono', Consolas, monospace"
BG, PANEL, LINE, TEXT, MUTED = "#0a0a0f", "#10101a", "#23232f", "#e8e6e1", "#8a8a96"
GOLD, COOL = "#d9b877", "#8fb4ff"
def w(n, s): open(os.path.join(OUT, n), "w", encoding="utf-8").write(s)
def esc(t): return html.escape(t, quote=True)

# ---------------- HERO ----------------
nodes = [(780,90),(860,150),(930,80),(820,230),(900,250),(720,190),(960,180),(700,80)]
edges = [(0,1),(1,2),(0,2),(1,3),(3,4),(1,4),(5,3),(5,0),(6,2),(6,4),(7,0),(7,5)]
g = ""
for i,(a,b) in enumerate(edges):
    x1,y1 = nodes[a]; x2,y2 = nodes[b]
    g += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{GOLD}" stroke-opacity="0.22"/>'
    g += f'<circle r="2" fill="{GOLD}"><animateMotion dur="{4+i%4}s" begin="{i*0.5}s" repeatCount="indefinite" path="M{x1},{y1} L{x2},{y2}"/></circle>'
for i,(x,y) in enumerate(nodes):
    g += f'<circle cx="{x}" cy="{y}" r="9" fill="none" stroke="{GOLD}" stroke-opacity="0.3"><animate attributeName="r" values="6;14;6" dur="{5+i%3}s" begin="{i*0.4}s" repeatCount="indefinite"/><animate attributeName="stroke-opacity" values="0.5;0;0.5" dur="{5+i%3}s" begin="{i*0.4}s" repeatCount="indefinite"/></circle>'
    g += f'<circle cx="{x}" cy="{y}" r="4" fill="{BG}" stroke="{GOLD}" stroke-width="1.5"/>'
w("hero.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 340" width="1000" height="340">
<defs>
<radialGradient id="m1" cx="0.15" cy="0.2" r="0.6"><stop offset="0" stop-color="#3b2f6e" stop-opacity="0.55"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient>
<radialGradient id="m2" cx="0.9" cy="0.9" r="0.6"><stop offset="0" stop-color="#6b5320" stop-opacity="0.5"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient>
<linearGradient id="nm" x1="0" x2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="{GOLD}"/></linearGradient>
<clipPath id="c"><rect width="1000" height="340" rx="20"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="1000" height="340" fill="{BG}"/><rect width="1000" height="340" fill="url(#m1)"/><rect width="1000" height="340" fill="url(#m2)"/>
{g}
<text x="64" y="86" font-family="{SANS}" font-size="12" letter-spacing="5" fill="{GOLD}">AI SYSTEMS  ·  AGENTS  ·  MACHINE LEARNING</text>
<line x1="64" y1="104" x2="124" y2="104" stroke="{GOLD}" stroke-width="1.5"/>
<text x="62" y="190" font-family="{SERIF}" font-size="84" font-weight="400" fill="url(#nm)" letter-spacing="1">Aryan Raj</text>
<text x="64" y="236" font-family="{SERIF}" font-size="21" font-style="italic" fill="#b9b7b0">I build AI systems, then try to break them.</text>
<text x="64" y="288" font-family="{SANS}" font-size="13" letter-spacing="2" fill="{MUTED}">MISN LAB, IIT DELHI   ·   NEW DELHI</text></g>
<rect x="1" y="1" width="998" height="338" rx="20" fill="none" stroke="{LINE}" stroke-width="2"/></svg>''')

# ---------------- NOW PANEL ----------------
cols = [("BUILDING","COALAI","Cost-aware LLM gateway with budgets, failover and audit trails."),
        ("BREAKING","Tripwire","Chaos tests that show if agent pipelines fail safely or silently."),
        ("RESEARCHING","LLM + GNN","Fusing language models and graph networks over EHR data.")]
b = ""
for i,(k,t,d) in enumerate(cols):
    x = 40+i*322
    words,cur,ls=d.split(),"",[]
    for wd in words:
        if len(cur)+len(wd)+1>34: ls.append(cur);cur=wd
        else: cur=(cur+" "+wd).strip()
    ls.append(cur)
    b += f'<text x="{x}" y="58" font-family="{SANS}" font-size="11" letter-spacing="4" fill="{GOLD}">{k}</text>'
    b += f'<text x="{x}" y="96" font-family="{SERIF}" font-size="28" fill="{TEXT}">{esc(t)}</text>'
    b += "".join(f'<text x="{x}" y="{126+j*21}" font-family="{SANS}" font-size="14" fill="{MUTED}">{esc(l)}</text>' for j,l in enumerate(ls))
    if i: b += f'<line x1="{x-24}" y1="40" x2="{x-24}" y2="170" stroke="{LINE}"/>'
w("now.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 200" width="1000" height="200">
<rect x="1" y="1" width="998" height="198" rx="16" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>{b}
<rect x="40" y="186" width="60" height="2" fill="{GOLD}"><animate attributeName="width" values="0;920;0" dur="9s" repeatCount="indefinite"/></rect></svg>''')

# ---------------- PROJECT CARDS ----------------
def dash(d, c, dur=3, extra=""):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="1.5" stroke-dasharray="4 6" {extra}><animate attributeName="stroke-dashoffset" from="20" to="0" dur="{dur}s" repeatCount="indefinite"/></path>'
def dot(x,y,c,r=5,fill=True): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c if fill else BG}" stroke="{c}" stroke-width="1.5"/>'
def mo_coalai(c):
    s = dot(0,100,c)
    for y in (20,100,180):
        s += dash(f"M0,100 C90,100 90,{y} 200,{y}", c)+dot(200,y,c,5,False)
    s += f'<circle cx="95" cy="100" r="18" fill="{BG}" stroke="{c}"/><text x="95" y="105" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{c}">$</text>'
    s += f'<circle r="3" fill="{c}"><animateMotion dur="3s" repeatCount="indefinite" path="M0,100 C90,100 90,20 200,20"/></circle>'
    return s
def mo_tripwire(c):
    s = ""
    for i in range(4): 
        x=i*70
        if i==2: s += f'<line x1="{x}" y1="100" x2="{x+30}" y2="100" stroke="{c}" stroke-width="1.5"/><line x1="{x+40}" y1="100" x2="{x+70}" y2="100" stroke="{c}" stroke-width="1.5" stroke-opacity="0.35"/>'
        else: s += f'<line x1="{x}" y1="100" x2="{x+70}" y2="100" stroke="{c}" stroke-opacity="0.45" stroke-width="1.5"/>'
    for i in range(5): s += dot(i*52.5 if False else i*52.5,100,c,6,i<3)
    s += f'<g stroke="#ff6b6b" stroke-width="2"><path d="M128,88 l12,24 M140,88 l-12,24"><animate attributeName="opacity" values="1;0.2;1" dur="1.2s" repeatCount="indefinite"/></path></g>'
    s += f'<circle r="3.5" fill="{c}"><animateMotion dur="3s" repeatCount="indefinite" path="M0,100 L125,100"/></circle>'
    return s
def mo_opspilot(c):
    s = dot(0,100,c)+dash("M0,100 L210,100",c,4)
    for i,x in enumerate((50,105,160)):
        s += f'<rect x="{x-12}" y="88" width="24" height="24" transform="rotate(45 {x} 100)" fill="{BG}" stroke="{c}" stroke-width="1.5"/>'
    s += dot(210,100,c,6)
    s += f'<circle r="3.5" fill="{c}"><animateMotion dur="4s" repeatCount="indefinite" path="M0,100 L210,100"/></circle>'
    s += f'<path d="M105,70 L105,40" stroke="{c}" stroke-opacity="0.5" stroke-dasharray="3 4"/><text x="105" y="30" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{c}" fill-opacity="0.8">escalate</text>'
    return s
def mo_echo(c):
    s=""
    for k in range(5):
        y0=20+k*40; 
        d=f"M0,{y0} C80,{y0} 100,{100+(k-2)*8} 210,{100+(k-2)*6}"
        s+=f'<path d="{d}" fill="none" stroke="{c}" stroke-opacity="{0.35+k*0.08}" stroke-width="1.5"/>'
        s+=f'<circle r="3" fill="{c}"><animateMotion dur="{3+k*0.3}s" repeatCount="indefinite" path="{d}"/></circle>'
    s+=f'<rect x="196" y="76" width="28" height="48" rx="6" fill="{c}" fill-opacity="0.12" stroke="{c}" stroke-dasharray="3 3"/>'
    return s
def mo_ground(c):
    pts={"r":(0,100),"a":(80,40),"b":(80,100),"c":(80,160),"a1":(170,20),"a2":(170,60),"b1":(170,100),"c1":(170,140),"c2":(170,180)}
    ed=[("r","a"),("r","b"),("r","c"),("a","a1"),("a","a2"),("b","b1"),("c","c1"),("c","c2")]
    s=""
    for p,q in ed:
        (x1,y1),(x2,y2)=pts[p],pts[q]
        s+=dash(f"M{x1},{y1} C{x1+40},{y1} {x2-40},{y2} {x2},{y2}",c,5)
    for k,(x,y) in pts.items(): s+=dot(x,y,c,6 if k=="r" else 4,k=="r")
    return s

def card(idx, name, title, tag, desc, stack, c, motif):
    words,cur,ls=desc.split(),"",[]
    for wd in words:
        if len(cur)+len(wd)+1>62: ls.append(cur);cur=wd
        else: cur=(cur+" "+wd).strip()
    ls.append(cur)
    dl="".join(f'<text x="96" y="{138+i*24}" font-family="{SANS}" font-size="15.5" fill="#b4b2ab">{esc(l)}</text>' for i,l in enumerate(ls))
    chips=f'<text x="96" y="226" font-family="{MONO}" font-size="12.5" fill="{c}" fill-opacity="0.9">{"   ·   ".join(esc(s) for s in stack)}</text>'
    w(f"project-{name}.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 260" width="1000" height="260">
<defs><linearGradient id="gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PANEL}"/><stop offset="1" stop-color="{BG}"/></linearGradient>
<radialGradient id="gw" cx="0.85" cy="0.5" r="0.5"><stop offset="0" stop-color="{c}" stop-opacity="0.13"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>
<rect x="1" y="1" width="998" height="258" rx="18" fill="url(#gl)" stroke="{LINE}" stroke-width="2"/>
<rect x="1" y="1" width="998" height="258" rx="18" fill="url(#gw)"/>
<text x="40" y="82" font-family="{SERIF}" font-size="20" font-style="italic" fill="{c}" fill-opacity="0.7">{idx}</text>
<text x="96" y="86" font-family="{SERIF}" font-size="38" fill="{TEXT}">{esc(title)}</text>
<text x="96" y="114" font-family="{SANS}" font-size="11" letter-spacing="4" fill="{c}">{esc(tag.upper())}</text>
{dl}
<line x1="96" y1="200" x2="156" y2="200" stroke="{c}" stroke-opacity="0.6"/>
{chips}
<g transform="translate(720,30)">{motif(c)}</g></svg>''')

card("01","coalai","COALAI","LLM gateway","One OpenAI-compatible endpoint in front of every model, with budgets, allowlists, failover and an audit trail. Cost-aware infrastructure for teams.",["Python","FastAPI","routing","budgets"],GOLD,mo_coalai)
card("02","tripwire","Tripwire","Chaos testing","Breaks a live five-agent clinical RAG pipeline with provider outages and budget exhaustion, then measures whether it fails safely or fails silently.",["Python","multi-agent","RAG","CI"],"#e58a7b",mo_tripwire)
card("03","opspilot","OpsPilot","Incident response","Provenance-aware multi-agent system that investigates alerts, resists prompt injection and only acts after deterministic safety gates.",["Python","LangGraph","agents","safety"],"#a99bf0",mo_opspilot)
card("04","echo","ECHO","Algorithmic antitrust","Five pricing agents, zero communication, and prices still converge above competitive levels. A lab to simulate and detect tacit collusion.",["Python","FastAPI","RL","simulation"],"#8fcfa3",mo_echo)
card("05","groundwork","groundwork-mcp","MCP server","Clones, parses and indexes any GitHub repo into a citation-grounded knowledge base. Fully local, zero cost, no cloud dependencies.",["Python","MCP","code search","local-first"],"#7cc6e8",mo_ground)

# ---------------- STACK ----------------
rows=[("LANGUAGES","Python  ·  SQL  ·  Java  ·  JavaScript"),
      ("AI / ML","LLMs  ·  LangGraph  ·  RAG  ·  MCP  ·  PyTorch  ·  GNNs  ·  LSTM  ·  XGBoost"),
      ("BACKEND","FastAPI  ·  WebSockets  ·  REST  ·  GitHub Actions"),
      ("DATA","Pandas  ·  PostgreSQL  ·  scikit-learn  ·  Power BI  ·  Jupyter")]
s=""
for i,(k,v) in enumerate(rows):
    y=62+i*52
    s+=f'<text x="40" y="{y}" font-family="{SANS}" font-size="11" letter-spacing="4" fill="{GOLD}">{k}</text><text x="220" y="{y+1}" font-family="{SERIF}" font-size="19" fill="{TEXT}">{esc(v)}</text>'
    if i<3: s+=f'<line x1="40" y1="{y+22}" x2="960" y2="{y+22}" stroke="{LINE}"/>'
w("stack.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 250" width="1000" height="250">
<rect x="1" y="1" width="998" height="248" rx="16" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>{s}</svg>''')

# ---------------- SECTION TITLES ----------------
for n,t in [("h-about","About"),("h-work","Selected work"),("h-more","More projects"),("h-stack","Toolkit"),("h-activity","Activity")]:
    w(f"{n}.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 70" width="1000" height="70">
<text x="0" y="46" font-family="{SERIF}" font-size="34" fill="{TEXT}">{t}</text>
<line x1="{len(t)*17+30}" y1="36" x2="1000" y2="36" stroke="{LINE}"/><circle cx="{len(t)*17+30}" cy="36" r="3" fill="{GOLD}"/></svg>''')

# ---------------- FOOTER ----------------
w("footer.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 140" width="1000" height="140">
<defs><linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity="0"/><stop offset="0.5" stop-color="{GOLD}"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient></defs>
<rect x="100" y="30" width="800" height="1" fill="url(#l)"/>
<text x="500" y="82" text-anchor="middle" font-family="{SERIF}" font-size="24" font-style="italic" fill="#c9c7c0">Reliable systems are the ones you've already tried to break.</text>
<text x="500" y="114" text-anchor="middle" font-family="{SANS}" font-size="11" letter-spacing="5" fill="{MUTED}">THANKS FOR STOPPING BY</text></svg>''')
print("ok")
