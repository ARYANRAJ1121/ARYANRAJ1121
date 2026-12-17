"""Generates the SVG visuals used by README.md. Run: python assets/generate.py"""
import os, html, math, random
OUT = os.path.dirname(os.path.abspath(__file__))
SERIF = "Georgia, 'Times New Roman', serif"
SANS = "'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
MONO = "'SF Mono', 'JetBrains Mono', Consolas, 'Courier New', monospace"
BG, PANEL, LINE, TEXT, MUTED = "#08080d", "#0f0f18", "#23232f", "#f0ede6", "#8a8a96"
GOLD, GREEN, RED = "#e6c07b", "#5ee6a0", "#ff5c6c"


def w(n, s):
    open(os.path.join(OUT, n), "w", encoding="utf-8").write(s)


def esc(t):
    return html.escape(t, quote=True)


GRID = ('<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#fff" stroke-opacity="0.035"/></pattern>'
        '<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" fill-opacity="0.28"/></pattern>')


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


# =============== HERO ===============
def hero():
    ny = 346
    xs = [120, 310, 500, 690, 880]
    labels = ["ingest", "plan", "retrieve", "verify", "answer"]
    s = ""
    for a, b in zip(xs, xs[1:]):
        s += f'<line x1="{a}" y1="{ny}" x2="{b}" y2="{ny}" stroke="#fff" stroke-opacity="0.14" stroke-width="2"/>'
    arc = f"M{xs[1]},{ny} C{xs[1]+90},{ny-80} {xs[3]-90},{ny-80} {xs[3]},{ny}"
    s += f'<path d="{arc}" fill="none" stroke="{GREEN}" stroke-width="2" stroke-dasharray="5 6" opacity="0"><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.40;0.43;0.80;0.83;1" dur="10s" repeatCount="indefinite"/></path>'
    s += f'<text x="640" y="{ny-74}" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="3" fill="{GREEN}" opacity="0">FALLBACK ENGAGED · FAILED SAFE ✓<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.50;0.54;0.80;0.83;1" dur="10s" repeatCount="indefinite"/></text>'
    s += f'<text x="{xs[2]}" y="{ny+46}" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="3" fill="{RED}" opacity="0">⚡ FAULT INJECTED<animate attributeName="opacity" values="0;0;1;0.4;1;0.4;1;0;0" keyTimes="0;0.32;0.34;0.4;0.46;0.52;0.6;0.78;1" dur="10s" repeatCount="indefinite"/></text>'
    for i, (x, lb) in enumerate(zip(xs, labels)):
        col = f'<animate attributeName="stroke" values="{GOLD};{GOLD};{RED};{RED};{GOLD};{GOLD}" keyTimes="0;0.31;0.33;0.76;0.80;1" dur="10s" repeatCount="indefinite"/>' if i == 2 else ""
        s += f'<circle cx="{x}" cy="{ny}" r="22" fill="{BG}" stroke="{GOLD}" stroke-width="2">{col}</circle>'
        s += f'<text x="{x}" y="{ny+5}" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{TEXT}">A{i+1}</text>'
        if i != 2:
            s += f'<text x="{x}" y="{ny+46}" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{MUTED}">{lb}</text>'
    s += f'<circle cx="{xs[2]}" cy="{ny}" r="22" fill="none" stroke="{RED}" stroke-width="2" opacity="0"><animate attributeName="r" values="22;22;70;70" keyTimes="0;0.32;0.45;1" dur="10s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;0;0.9;0;0" keyTimes="0;0.32;0.34;0.45;1" dur="10s" repeatCount="indefinite"/></circle>'
    s += f'<circle r="5" fill="{GOLD}"><animateMotion dur="10s" repeatCount="indefinite" path="M{xs[0]},{ny} L{xs[2]-22},{ny}" keyPoints="0;0;1;1" keyTimes="0;0.02;0.31;1" calcMode="linear"/><animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;0.02;0.31;0.32;1" dur="10s" repeatCount="indefinite"/></circle>'
    path_b = f"M{xs[1]},{ny} C{xs[1]+90},{ny-80} {xs[3]-90},{ny-80} {xs[3]},{ny} L{xs[4]-22},{ny}"
    s += f'<circle r="5" fill="{GREEN}" opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="{path_b}" keyPoints="0;0;1;1" keyTimes="0;0.43;0.78;1" calcMode="linear"/><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.43;0.45;0.78;0.80;1" dur="10s" repeatCount="indefinite"/></circle>'
    phrase = "LLM GATEWAYS  ✦  AGENT RELIABILITY  ✦  CHAOS TESTING  ✦  RAG  ✦  PROMPT-INJECTION DEFENSE  ✦  GRAPH NEURAL NETS  ✦  MCP  ✦  COST-AWARE AI  ✦  "
    TW = 1500
    tick = (f'<g clip-path="url(#tk)"><g><animateTransform attributeName="transform" type="translate" from="0 0" to="-{TW} 0" dur="40s" repeatCount="indefinite"/>'
            + "".join(f'<text x="{k*TW}" y="428" textLength="{TW}" lengthAdjust="spacing" xml:space="preserve" font-family="{MONO}" font-size="11" fill="{MUTED}">{esc(phrase)}</text>' for k in range(3))
            + '</g></g>')
    glitch = ""
    for dx, col in ((5, RED), (-5, "#4fd8ff")):
        glitch += (f'<g opacity="0"><text x="{60+dx}" y="196" font-family="{SERIF}" font-size="124" letter-spacing="-2" fill="{col}">Aryan Raj</text>'
                   '<animate attributeName="opacity" values="0;0;0.75;0;0.55;0;0" keyTimes="0;0.60;0.605;0.615;0.62;0.63;1" dur="7s" repeatCount="indefinite"/></g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 450" width="1000" height="450">
<defs>{GRID}
<radialGradient id="m1" cx="0.1" cy="0.1" r="0.7"><stop offset="0" stop-color="#4b2f8f" stop-opacity="0.55"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient>
<radialGradient id="m2" cx="0.95" cy="0.75" r="0.6"><stop offset="0" stop-color="#8a5a12" stop-opacity="0.45"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient>
<linearGradient id="nm" x1="0" x2="1"><stop offset="0" stop-color="#fff"/><stop offset="0.6" stop-color="#f5e6c4"/><stop offset="1" stop-color="{GOLD}"/></linearGradient>
<clipPath id="c"><rect width="1000" height="450" rx="22"/></clipPath><clipPath id="tk"><rect x="0" y="414" width="1000" height="24"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="1000" height="450" fill="{BG}"/><rect width="1000" height="450" fill="url(#m1)"/><rect width="1000" height="450" fill="url(#m2)"/><rect width="1000" height="450" fill="url(#grid)"/>
<circle cx="64" cy="58" r="5" fill="{RED}"><animate attributeName="opacity" values="1;0.2;1" dur="1.4s" repeatCount="indefinite"/></circle>
<text x="80" y="62" font-family="{MONO}" font-size="12" letter-spacing="4" fill="{GOLD}">LIVE  ·  CHAOS RUN 1121  ·  5 AGENTS</text>
{glitch}
<text x="60" y="196" font-family="{SERIF}" font-size="124" letter-spacing="-2" fill="url(#nm)">Aryan Raj</text>
<text x="64" y="242" font-family="{SERIF}" font-size="26" font-style="italic" fill="#c9c6bd">I build AI systems, then I try to break them.</text>
<text x="64" y="276" font-family="{SANS}" font-size="12" letter-spacing="4" fill="{MUTED}">MISN LAB · IIT DELHI  /  NEW DELHI, IN</text>
<line x1="40" y1="316" x2="960" y2="316" stroke="#fff" stroke-opacity="0.06"/>
{s}
<line x1="40" y1="406" x2="960" y2="406" stroke="#fff" stroke-opacity="0.06"/>{tick}
<rect width="1000" height="450" fill="url(#scan)" opacity="0.5"/></g>
<rect x="1" y="1" width="998" height="448" rx="22" fill="none" stroke="{LINE}" stroke-width="2"/></svg>'''


w("hero.svg", hero())


# =============== CONSOLE ===============
def ecg(x0, x1, y, beats, flat_from=None, spike=None):
    d = f"M{x0},{y}"
    step = (x1 - x0) / beats
    for i in range(beats):
        bx = x0 + i * step
        if flat_from is not None and bx >= flat_from:
            d += f" L{x1},{y}"
            return d
        d += f" L{bx+step*0.25:.1f},{y} l6,-8 l6,30 l6,-48 l6,34 l6,-8 L{bx+step:.1f},{y}"
        if spike is not None and i == spike:
            d += f" l8,-46 l8,70 l8,-34 L{bx+step+30:.1f},{y}"
    return d


def console():
    L = [("$ ", "tripwire run --inject provider_outage --agents 5", TEXT),
         ("  ▸ ", "gateway ............ DOWN (injected)", "#c9c6bd"),
         ("  ▸ ", "circuit breaker .... OPENED", "#c9c6bd"),
         ("  ▸ ", "fallback model ..... ENGAGED", "#c9c6bd"),
         ("  ▸ ", "budget cap ......... HELD", "#c9c6bd"),
         ("✓ ", "verdict: FAILED SAFE", GREEN),
         ("$ ", 'git commit -m "break it first, then ship it"', TEXT)]
    cw, D = 9.0, 18
    body, defs = "", ""
    for i, (p, t, col) in enumerate(L):
        y = 92 + i * 34
        full = len(p) + len(t)
        st = 0.04 + i * 0.095
        en = st + min(0.09, full * 0.0016)
        defs += f'<clipPath id="k{i}"><rect x="30" y="{y-20}" width="0" height="28"><animate attributeName="width" values="0;0;{full*cw+8};{full*cw+8};0" keyTimes="0;{st:.3f};{en:.3f};0.96;1" dur="{D}s" repeatCount="indefinite"/></rect></clipPath>'
        pc = GREEN if p.startswith("✓") else (GOLD if p.startswith("$") else MUTED)
        body += f'<g clip-path="url(#k{i})"><text x="30" y="{y}" xml:space="preserve" font-family="{MONO}" font-size="15"><tspan fill="{pc}">{esc(p)}</tspan><tspan fill="{col}">{esc(t)}</tspan></text></g>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 350" width="1000" height="350">
<defs>{defs}</defs>
<rect x="1" y="1" width="998" height="348" rx="16" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>
<path d="M1 17a16 16 0 0 1 16-16h966a16 16 0 0 1 16 16v28H1z" fill="#14141f"/>
<circle cx="28" cy="23" r="6" fill="#ff5f56"/><circle cx="50" cy="23" r="6" fill="#ffbd2e"/><circle cx="72" cy="23" r="6" fill="#27c93f"/>
<text x="500" y="28" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{MUTED}">how-i-work.sh</text>
<g transform="translate(0,12)">{body}</g>
<rect x="30" y="296" width="10" height="18" fill="{GOLD}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect></svg>'''


w("console.svg", console())

# =============== NOW ===============
cols = [("BUILDING", "COALAI", "A cost-aware gateway in front of every LLM."),
        ("BREAKING", "Tripwire", "Faults injected into live agent pipelines."),
        ("RESEARCHING", "LLM × GNN", "Language models meet graphs on EHR data.")]
b = ""
for i, (k, t, d) in enumerate(cols):
    x = 44 + i * 320
    b += f'<text x="{x}" y="58" font-family="{MONO}" font-size="11" letter-spacing="4" fill="{GOLD}">{k}</text><text x="{x}" y="104" font-family="{SERIF}" font-size="34" fill="{TEXT}">{esc(t)}</text><text x="{x}" y="138" font-family="{SANS}" font-size="14" fill="{MUTED}">{esc(d)}</text>'
    if i:
        b += f'<line x1="{x-26}" y1="38" x2="{x-26}" y2="150" stroke="{LINE}"/>'
w("now.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 190" width="1000" height="190">
<rect x="1" y="1" width="998" height="188" rx="16" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>{b}
<rect x="44" y="174" width="40" height="2" fill="{GOLD}"><animate attributeName="width" values="0;912;0" dur="9s" repeatCount="indefinite"/></rect></svg>''')


# =============== PROJECT MOTIFS ===============
def head(c, text):
    return f'<text x="0" y="14" font-family="{MONO}" font-size="11" letter-spacing="3" fill="{c}" fill-opacity="0.8">{text}</text>'


def m_coalai(c):
    s = head(c, "REQUESTS → GATEWAY → MODELS")
    cx, cy = 90, 130
    hexp = " ".join(f"{cx+34*math.cos(math.pi/3*k):.1f},{cy+34*math.sin(math.pi/3*k):.1f}" for k in range(6))
    s += f'<polygon points="{hexp}" fill="{BG}" stroke="{c}" stroke-width="2"/><text x="{cx}" y="{cy+5}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{c}">$</text>'
    s += f'<circle cx="{cx}" cy="{cy}" r="34" fill="none" stroke="{c}"><animate attributeName="r" values="34;56;34" dur="3s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.5;0;0.5" dur="3s" repeatCount="indefinite"/></circle>'
    for j in range(3):
        s += f'<circle r="3.5" fill="{c}"><animateMotion dur="1.6s" begin="{j*0.55}s" repeatCount="indefinite" path="M0,{cy} L{cx-34},{cy}"/></circle>'
    for k, (mx, my, nm) in enumerate([(290, 50, "model·A"), (290, 130, "model·B"), (290, 210, "model·C")]):
        pth = f"M{cx+34},{cy} C{cx+100},{cy} {mx-70},{my} {mx},{my}"
        s += f'<path d="{pth}" fill="none" stroke="{c}" stroke-opacity="0.35" stroke-dasharray="3 5"/>'
        anim = f'<animate attributeName="stroke" values="{c};{RED};{RED};{c}" keyTimes="0;0.5;0.8;1" dur="6s" repeatCount="indefinite"/>' if k == 1 else ""
        s += f'<rect x="{mx}" y="{my-16}" width="76" height="32" rx="8" fill="{BG}" stroke="{c}" stroke-opacity="{1 if k==1 else 0.5}" stroke-width="1.5">{anim}</rect>'
        s += f'<text x="{mx+38}" y="{my+4}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{TEXT}">{nm}</text>'
        for j in range(3):
            s += f'<circle r="3.5" fill="{c}"><animateMotion dur="2.4s" begin="{j*0.8+k*0.27}s" repeatCount="indefinite" path="{pth}"/></circle>'
    s += f'<text x="328" y="170" text-anchor="middle" font-family="{MONO}" font-size="10" letter-spacing="2" fill="{RED}" opacity="0"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;0.5;0.55;0.8;0.85" dur="6s" repeatCount="indefinite"/>FAILOVER</text>'
    s += f'<text x="0" y="262" font-family="{MONO}" font-size="11" letter-spacing="3" fill="{MUTED}">BUDGET</text><rect x="70" y="253" width="300" height="8" rx="4" fill="#fff" fill-opacity="0.08"/><rect x="70" y="253" width="0" height="8" rx="4" fill="{c}"><animate attributeName="width" values="0;300;300;0" keyTimes="0;0.8;0.9;1" dur="6s" repeatCount="indefinite"/></rect>'
    return s


def m_tripwire(c):
    s = head(c, "SAME FAULT · TWO OUTCOMES")
    for k, (y, lab, col, flat) in enumerate(((95, "FAILS SAFE ✓", GREEN, None), (205, "FAILS SILENT ✗", RED, 230))):
        s += f'<rect x="0" y="{y-45}" width="400" height="90" rx="10" fill="#000" fill-opacity="0.35" stroke="#fff" stroke-opacity="0.08"/>'
        d = ecg(14, 386, y, 8, flat_from=flat, spike=2)
        s += f'<path d="{d}" pathLength="1" fill="none" stroke="{col}" stroke-width="2.2" stroke-linejoin="round" stroke-dasharray="1" stroke-dashoffset="1"><animate attributeName="stroke-dashoffset" values="1;0;0;1" keyTimes="0;0.6;0.92;1" dur="6s" repeatCount="indefinite"/></path>'
        s += f'<text x="14" y="{y-30}" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{col}">{lab}</text>'
    return s


def m_ops(c):
    cx, cy = 200, 135
    s = head(c, "ALERT → INVESTIGATE → GATE → ACT")
    for r in (35, 70, 105):
        s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c}" stroke-opacity="0.22"/>'
    s += f'<line x1="{cx-110}" y1="{cy}" x2="{cx+110}" y2="{cy}" stroke="{c}" stroke-opacity="0.15"/><line x1="{cx}" y1="{cy-110}" x2="{cx}" y2="{cy+110}" stroke="{c}" stroke-opacity="0.15"/>'
    s += f'<defs><linearGradient id="sw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c}" stop-opacity="0"/><stop offset="1" stop-color="{c}" stop-opacity="0.55"/></linearGradient></defs>'
    ex, ey = cx + 105 * math.cos(-0.7), cy + 105 * math.sin(-0.7)
    s += f'<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="5s" repeatCount="indefinite"/><path d="M{cx},{cy} L{cx+105},{cy} A105,105 0 0 0 {ex:.1f},{ey:.1f} Z" fill="url(#sw)"/><line x1="{cx}" y1="{cy}" x2="{cx+105}" y2="{cy}" stroke="{c}" stroke-width="2"/></g>'
    for dx, dy, bad in [(60, -40, False), (-30, -75, True), (-80, 30, False), (40, 70, True), (90, 10, False)]:
        col = RED if bad else GREEN
        ang = (math.degrees(math.atan2(dy, dx)) % 360) / 360
        extra = ""
        if bad:
            extra = f'<rect x="{cx+dx-11}" y="{cy+dy-11}" width="22" height="22" rx="4" fill="none" stroke="{c}" stroke-dasharray="3 3"/><text x="{cx+dx+14}" y="{cy+dy-10}" font-family="{MONO}" font-size="10" fill="{RED}">BLOCKED</text>'
        s += (f'<g opacity="0"><circle cx="{cx+dx}" cy="{cy+dy}" r="5" fill="{col}"/><circle cx="{cx+dx}" cy="{cy+dy}" r="5" fill="none" stroke="{col}"><animate attributeName="r" values="5;16" dur="1.2s" repeatCount="indefinite"/></circle>{extra}'
              f'<animate attributeName="opacity" values="0;1;1;0.2;0" keyTimes="0;0.01;0.6;0.95;1" dur="5s" begin="{ang*5:.2f}s" repeatCount="indefinite"/></g>')
    return s


def m_echo(c):
    s = head(c, "5 AGENTS · 0 MESSAGES · 1 PRICE")
    X0, X1, Y0, Y1 = 10, 390, 40, 250
    s += f'<rect x="0" y="{Y0+20}" width="400" height="50" fill="{RED}" fill-opacity="0.07"/><line x1="0" y1="{Y0+45}" x2="400" y2="{Y0+45}" stroke="{RED}" stroke-opacity="0.5" stroke-dasharray="4 5"/><text x="396" y="{Y0+38}" text-anchor="end" font-family="{MONO}" font-size="10" letter-spacing="2" fill="{RED}">COLLUSIVE LEVEL</text>'
    s += f'<line x1="0" y1="{Y1-35}" x2="400" y2="{Y1-35}" stroke="{c}" stroke-opacity="0.5" stroke-dasharray="4 5"/><text x="396" y="{Y1-42}" text-anchor="end" font-family="{MONO}" font-size="10" letter-spacing="2" fill="{c}">COMPETITIVE LEVEL</text>'
    cols = [c, "#7cc6e8", "#e6c07b", "#b3a6ff", "#ff8a7a"]
    for k in range(5):
        pts = []
        for i in range(61):
            t = i / 60
            e = t * t * (3 - 2 * t)
            start = Y1 - 30 - k * 22 + (k % 2) * 18
            target = Y0 + 42 + (k - 2) * 6
            y = start + (target - start) * e + math.sin(t * 22 + k * 1.7) * (1 - e) * 18
            pts.append(f"{X0+(X1-X0)*t:.1f},{y:.1f}")
        s += f'<polyline points="{" ".join(pts)}" pathLength="1" fill="none" stroke="{cols[k]}" stroke-width="2" stroke-linejoin="round" stroke-dasharray="1" stroke-dashoffset="1"><animate attributeName="stroke-dashoffset" values="1;0;0;1" keyTimes="0;0.7;0.93;1" dur="7s" repeatCount="indefinite"/></polyline>'
    return s


def m_ground(c):
    s = head(c, "REPO → GRAPH → CITED ANSWER")
    random.seed(7)
    nodes = [(60, 140, None)]
    for i in range(15):
        p = random.randrange(len(nodes))
        px, py, _ = nodes[p]
        a = random.uniform(-1.1, 1.1)
        r = random.uniform(55, 85)
        nodes.append((min(385, max(20, px + math.cos(a) * r)), min(245, max(35, py + math.sin(a) * r * 1.2)), p))
    D = 9
    for i, (x, y, p) in enumerate(nodes):
        t0 = 0.03 + i * 0.045
        kt = f"0;{t0:.3f};{t0+0.03:.3f};0.92;1"
        if p is not None:
            px, py, _ = nodes[p]
            s += f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="{c}" stroke-opacity="0.5" opacity="0"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="{kt}" dur="{D}s" repeatCount="indefinite"/></line>'
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{7 if i==0 else 4.5}" fill="{BG}" stroke="{c}" stroke-width="1.8" opacity="0"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="{kt}" dur="{D}s" repeatCount="indefinite"/></circle>'
    tx, ty, _ = nodes[11]
    bx = min(max(tx - 75, 0), 250)
    s += f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="12" fill="none" stroke="{GOLD}" stroke-width="2" opacity="0"><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.72;0.75;0.9;0.93;1" dur="{D}s" repeatCount="indefinite"/></circle>'
    s += f'<g opacity="0"><rect x="{bx:.1f}" y="{ty+16:.1f}" width="150" height="22" rx="6" fill="{PANEL}" stroke="{GOLD}"/><text x="{bx+75:.1f}" y="{ty+31:.1f}" text-anchor="middle" font-family="{MONO}" font-size="10.5" fill="{GOLD}">[src/auth.py:42]</text><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.76;0.79;0.9;0.93;1" dur="{D}s" repeatCount="indefinite"/></g>'
    return s


def card(idx, name, title, tag, desc, stack, c, motif):
    ls = wrap(desc, 44)
    dl = "".join(f'<text x="48" y="{170+i*24}" font-family="{SANS}" font-size="15" fill="#bdbab2">{esc(l)}</text>' for i, l in enumerate(ls))
    chips, x = "", 48
    for sname in stack:
        wd = 18 + len(sname) * 7.6
        chips += f'<rect x="{x}" y="250" width="{wd}" height="26" rx="13" fill="none" stroke="{c}" stroke-opacity="0.55"/><text x="{x+wd/2}" y="267" text-anchor="middle" font-family="{MONO}" font-size="11.5" fill="{c}">{esc(sname)}</text>'
        x += wd + 8
    w(f"project-{name}.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 310" width="1000" height="310">
<defs>{GRID}<linearGradient id="gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PANEL}"/><stop offset="1" stop-color="{BG}"/></linearGradient>
<radialGradient id="gw" cx="0.8" cy="0.4" r="0.55"><stop offset="0" stop-color="{c}" stop-opacity="0.16"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>
<clipPath id="cc"><rect x="1" y="1" width="998" height="308" rx="20"/></clipPath></defs>
<g clip-path="url(#cc)"><rect width="1000" height="310" fill="url(#gl)"/><rect width="1000" height="310" fill="url(#grid)"/><rect width="1000" height="310" fill="url(#gw)"/>
<text x="46" y="70" font-family="{SERIF}" font-size="20" font-style="italic" fill="{c}" fill-opacity="0.8">{idx}</text>
<text x="46" y="122" font-family="{SERIF}" font-size="52" fill="{TEXT}">{esc(title)}</text>
<text x="48" y="146" font-family="{MONO}" font-size="11" letter-spacing="4" fill="{c}">{esc(tag.upper())}</text>
{dl}{chips}
<line x1="590" y1="30" x2="590" y2="280" stroke="{c}" stroke-opacity="0.2"/>
<g transform="translate(600,36) scale(0.96)">{motif(c)}</g></g>
<rect x="1" y="1" width="998" height="308" rx="20" fill="none" stroke="{LINE}" stroke-width="2"/></svg>''')


card("01", "coalai", "COALAI", "LLM gateway", "One OpenAI-compatible endpoint in front of every model, with budgets, allowlists, failover and an audit trail.", ["FastAPI", "routing", "budgets", "audit"], GOLD, m_coalai)
card("02", "tripwire", "Tripwire", "Chaos testing", "Injects outages and budget exhaustion into a live five-agent clinical RAG pipeline, then checks if it fails safe or silent.", ["multi-agent", "RAG", "chaos", "CI"], "#ff8a7a", m_tripwire)
card("03", "opspilot", "OpsPilot", "Incident response", "Multi-agent incident response that investigates alerts, resists prompt injection and acts only behind safety gates.", ["LangGraph", "agents", "safety", "Slack"], "#b3a6ff", m_ops)
card("04", "echo", "ECHO", "Algorithmic antitrust", "Five pricing agents, no communication, and prices still converge. A lab to simulate and detect tacit collusion.", ["FastAPI", "RL", "simulation", "WebSocket"], GREEN, m_echo)
card("05", "groundwork", "groundwork-mcp", "MCP server", "Turns any GitHub repo into a citation-grounded knowledge base. Fully local, zero cost, no cloud.", ["MCP", "code search", "local-first"], "#7cd4ff", m_ground)

# =============== MINI CARDS ===============
minis = [("battery", "Battery Diagnostics", "NASA PCOE", "LSTM for charge, XGBoost for health, LSTM for remaining life.", "#e6c07b"),
         ("risk", "Risk Intelligence Engine", "FINTECH ML", "Credit default prediction, anomaly detection and risk dashboards.", "#ff8a7a"),
         ("gnn", "LLM × GNN on EHR", "IIT DELHI", "Graph networks and language models over structured and free-text records.", "#b3a6ff"),
         ("supply", "Supply-Chain Intelligence", "FORECASTING", "Demand forecasting and cost optimisation for manufacturing.", "#5ee6a0"),
         ("f1", "F1 Replay + Predictor", "FASTF1", "Telemetry race replay and a 2025 season results model.", "#7cd4ff"),
         ("retention", "Retention & Churn Lab", "A/B TESTING", "Olist and EdTech retention, statistical tests and experiments.", "#e6c07b")]
for n, t, tag, d, c in minis:
    ls = wrap(d, 48)
    pts = " ".join(f"{330+i*8},{80-(math.sin(i*0.55+len(n))*14+i*0.9):.1f}" for i in range(20))
    w(f"mini-{n}.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 490 130" width="490" height="130">
<defs><linearGradient id="g" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="{PANEL}"/><stop offset="1" stop-color="{BG}"/></linearGradient></defs>
<rect x="1" y="1" width="488" height="128" rx="14" fill="url(#g)" stroke="{LINE}" stroke-width="2"/>
<rect x="1" y="26" width="3" height="40" fill="{c}"/>
<text x="24" y="38" font-family="{MONO}" font-size="10" letter-spacing="3" fill="{c}">{esc(tag)}</text>
<text x="24" y="68" font-family="{SERIF}" font-size="23" fill="{TEXT}">{esc(t)}</text>
{"".join(f'<text x="24" y="{92+i*19}" font-family="{SANS}" font-size="13" fill="{MUTED}">{esc(l)}</text>' for i, l in enumerate(ls))}
<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="1.8" stroke-opacity="0.8" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"><animate attributeName="stroke-dashoffset" values="1;0;0;1" keyTimes="0;0.5;0.9;1" dur="5s" repeatCount="indefinite"/></polyline></svg>''')


# =============== ORBIT STACK ===============
def orbit():
    cx, cy = 500, 270
    rings = [(95, ["Python", "SQL", "Java", "JavaScript"], 45, 1, GOLD),
             (170, ["LLMs", "RAG", "MCP", "LangGraph", "Agents"], 70, -1, "#b3a6ff"),
             (240, ["PyTorch", "GNNs", "FastAPI", "PostgreSQL", "XGBoost", "scikit-learn", "Pandas"], 100, 1, "#7cd4ff")]
    s = ""
    for r, items, dur, d, col in rings:
        s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-opacity="0.25" stroke-dasharray="2 6"/>'
    for r, items, dur, d, col in rings:
        fr, to = (0, 360) if d == 1 else (360, 0)
        g = f'<g><animateTransform attributeName="transform" type="rotate" from="{fr} {cx} {cy}" to="{to} {cx} {cy}" dur="{dur}s" repeatCount="indefinite"/>'
        for i, it in enumerate(items):
            a = 2 * math.pi * i / len(items) - math.pi / 2
            x, y = cx + r * math.cos(a), cy + r * math.sin(a)
            wd = 20 + len(it) * 8
            cfrom, cto = (0, -360) if d == 1 else (0, 360)
            g += (f'<g transform="translate({x:.1f},{y:.1f})"><g><animateTransform attributeName="transform" type="rotate" from="{cfrom}" to="{cto}" dur="{dur}s" repeatCount="indefinite"/>'
                  f'<rect x="{-wd/2}" y="-14" width="{wd}" height="28" rx="14" fill="{BG}" stroke="{col}" stroke-opacity="0.8"/><text y="5" text-anchor="middle" font-family="{MONO}" font-size="12.5" fill="{TEXT}">{esc(it)}</text></g></g>')
        s += g + '</g>'
    s += (f'<circle cx="{cx}" cy="{cy}" r="46" fill="{BG}" stroke="{GOLD}" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="46" fill="none" stroke="{GOLD}"><animate attributeName="r" values="46;70;46" dur="4s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.6;0;0.6" dur="4s" repeatCount="indefinite"/></circle>'
          f'<text x="{cx}" y="{cy+12}" text-anchor="middle" font-family="{SERIF}" font-size="34" font-style="italic" fill="{GOLD}">AR</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 540" width="1000" height="540">
<defs>{GRID}<radialGradient id="o" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#4b2f8f" stop-opacity="0.35"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient></defs>
<rect x="1" y="1" width="998" height="538" rx="22" fill="{BG}" stroke="{LINE}" stroke-width="2"/><rect x="1" y="1" width="998" height="538" rx="22" fill="url(#grid)"/><rect width="1000" height="540" fill="url(#o)"/>{s}</svg>'''


w("stack.svg", orbit())

# =============== HEADINGS ===============
for n, num, t in [("h-about", "01", "About"), ("h-work", "02", "Selected work"), ("h-more", "03", "More experiments"), ("h-stack", "04", "Toolkit"), ("h-activity", "05", "Signal")]:
    tw = len(t) * 18
    w(f"{n}.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 80" width="1000" height="80">
<text x="2" y="50" font-family="{MONO}" font-size="14" letter-spacing="3" fill="{GOLD}">{num} /</text>
<text x="62" y="54" font-family="{SERIF}" font-size="38" fill="{TEXT}">{t}</text>
<line x1="{62+tw+24}" y1="42" x2="1000" y2="42" stroke="{LINE}"/><circle cx="{62+tw+24}" cy="42" r="3.5" fill="{GOLD}"><animate attributeName="cx" values="{62+tw+24};1000;{62+tw+24}" dur="8s" repeatCount="indefinite"/></circle></svg>''')

# =============== FOOTER ===============
w("footer.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 170" width="1000" height="170">
<defs><linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity="0"/><stop offset="0.5" stop-color="{GOLD}"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient></defs>
<path d="{ecg(40,960,40,9)}" fill="none" stroke="url(#l)" stroke-width="2" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"><animate attributeName="stroke-dashoffset" values="1;0;0;1" keyTimes="0;0.6;0.9;1" dur="6s" repeatCount="indefinite"/></path>
<text x="500" y="104" text-anchor="middle" font-family="{SERIF}" font-size="28" font-style="italic" fill="#d6d3ca">Reliable systems are the ones you've already tried to break.</text>
<text x="500" y="140" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="6" fill="{MUTED}">THANKS FOR STOPPING BY</text></svg>''')
print("ok")
