"""Cinematic 36-second hero. One master timeline; every element is keyed to it.
Run via generate.py (or: python assets/hero_cinematic.py)."""
import os, math, random, html

OUT = os.path.dirname(os.path.abspath(__file__))
SANS = "-apple-system, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Consolas, 'Liberation Mono', monospace"
BG, PANEL, LINE, TEXT, MUTED = "#0d1117", "#161b22", "#30363d", "#e6edf3", "#8b949e"
BLUE, GREEN, RED, AMBER = "#58a6ff", "#3fb950", "#f85149", "#e3b341"
T = 36.0
W, H = 1000, 640
esc = lambda t: html.escape(t, quote=True)


# ---------- timeline helpers ----------
def _norm(pts):
    pts = sorted(pts, key=lambda p: p[0])
    out = []
    for t, v in pts:
        t = min(max(t, 0), T)
        if out and t <= out[-1][0]:
            if out[-1][0] >= T - 0.002:
                continue
            t = min(out[-1][0] + 0.001, T)
        out.append((t, v))
    if out[0][0] > 0:
        out.insert(0, (0, out[0][1]))
    if out[-1][0] < T:
        out.append((T, out[-1][1]))
    else:
        out[-1] = (T, out[-1][1])
    return out


def anim(attr, pts, tag="animate", extra=""):
    pts = _norm(pts)
    vals = ";".join(str(v) for _, v in pts)
    kt = ";".join(f"{t/T:.5f}" for t, _ in pts)
    return f'<{tag} attributeName="{attr}" values="{vals}" keyTimes="{kt}" dur="{T}s" repeatCount="indefinite" {extra}/>'


def appear(t0, t1, fade=0.25):
    return anim("opacity", [(0, 0), (t0, 0), (t0 + fade, 1), (t1, 1), (t1 + fade, 0), (T, 0)])


def vis(t0, t1):  # instant on/off
    return anim("opacity", [(0, 0), (t0, 0), (t0 + 0.01, 1), (t1, 1), (t1 + 0.01, 0), (T, 0)])


def color_tl(attr, base, spans):
    """spans: [(t0, t1, color)] on top of base color, with 0.15s blends."""
    pts = [(0, base)]
    for t0, t1, c in spans:
        pts += [(t0, base), (t0 + 0.15, c), (t1, c), (t1 + 0.15, base)]
    return anim(attr, pts)


def wipe_clip(cid, x, y, w, h, t0, t1, tend=None, reset_at=None):
    pts = [(0, 0), (t0, 0), (t1, w)]
    if tend:
        pts += [(tend, w), (tend + 0.01, 0)]
    return f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="0" height="{h}">{anim("width", pts)}</rect></clipPath>'


# ---------- building blocks ----------
def sprite(cell, acc):
    """Small agent robot, centered on (0,0)."""
    C = cell
    def R(x, y, w, h, fill, o=1):
        return f'<rect x="{(x-14)*C:.2f}" y="{(y-15)*C:.2f}" width="{w*C:.2f}" height="{h*C:.2f}" fill="{fill}" opacity="{o}"/>'
    BODY, SHADE = "#c9d1d9", "#8b949e"
    s = f'<g><animate attributeName="opacity" values="1;0.5;1" dur="0.3s" repeatCount="indefinite"/>{R(11,27,6,2,"#ffa657")}{R(12,29,4,2,"#f85149")}</g>'
    s += R(8, 17, 12, 9, BODY) + R(8, 24, 12, 2, SHADE) + R(11, 19, 6, 4, BG) + R(13, 20, 2, 2, acc)
    s += R(4, 18, 3, 7, BODY) + R(21, 18, 3, 7, BODY) + R(3, 16, 5, 2, acc) + R(20, 16, 5, 2, acc)
    s += R(7, 4, 14, 12, BODY) + R(6, 5, 16, 10, BODY) + R(7, 14, 14, 2, SHADE) + R(4, 8, 2, 4, SHADE) + R(22, 8, 2, 4, SHADE)
    s += R(13, 1, 2, 3, SHADE) + f'<g><animate attributeName="opacity" values="1;0.2;1" dur="1.2s" repeatCount="indefinite"/>{R(12,0,4,2,acc)}</g>'
    s += R(8, 7, 12, 6, BG)
    for ex in (10, 16):
        s += (f'<rect x="{(ex-14)*C:.2f}" y="{(8-15)*C:.2f}" width="{2*C:.2f}" height="{3*C:.2f}" fill="{acc}">'
              f'<animate attributeName="height" values="{3*C:.2f};{3*C:.2f};{C/3:.2f};{3*C:.2f};{3*C:.2f}" keyTimes="0;0.9;0.93;0.96;1" dur="3s" repeatCount="indefinite"/></rect>')
    s += R(12, 14, 4, 1, acc, 0.7)
    return s


def build():
    random.seed(11)
    NY = 372
    XS = [130, 315, 500, 685, 870]
    LABELS = ["ingest", "plan", "retrieve", "verify", "answer"]
    FAULT, BREAK, SPAWN, STAMP, HEAL = 14.5, 17.0, 19.0, 22.0, 30.5
    defs, body = "", ""

    # ----- gradients / clips -----
    defs += f'''<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1" fill="#fff" fill-opacity="0.05"/></pattern>
<radialGradient id="gB" cx="0.15" cy="0.05" r="0.75"><stop offset="0" stop-color="{BLUE}" stop-opacity="0.20"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
<radialGradient id="gR" cx="0.5" cy="0.45" r="0.8"><stop offset="0.35" stop-color="{RED}" stop-opacity="0"/><stop offset="1" stop-color="{RED}" stop-opacity="0.45"/></radialGradient>
<radialGradient id="gG" cx="0.5" cy="0.6" r="0.7"><stop offset="0" stop-color="{GREEN}" stop-opacity="0.22"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></radialGradient>
<linearGradient id="nm" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#9fc4ff"/></linearGradient>
<linearGradient id="sweepG" x1="0" x2="1"><stop offset="0" stop-color="{GREEN}" stop-opacity="0"/><stop offset="0.5" stop-color="{GREEN}" stop-opacity="0.35"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></linearGradient>
<linearGradient id="shine" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<clipPath id="card"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16"/></clipPath>
<clipPath id="nameText"><text x="46" y="170" font-family="{SANS}" font-size="96" font-weight="800" letter-spacing="-3">Aryan Raj</text></clipPath>
<clipPath id="tk"><rect x="0" y="596" width="{W}" height="26"/></clipPath>'''
    defs += wipe_clip("wName", 40, 80, 640, 110, 0.6, 2.3)
    defs += wipe_clip("wTag", 40, 190, 700, 34, 2.5, 4.1)
    defs += wipe_clip("wSub", 40, 228, 900, 28, 3.7, 5.2)

    # ----- background layers -----
    body += f'<rect width="{W}" height="{H}" fill="{BG}"/><rect width="{W}" height="{H}" fill="url(#dots)"/>'
    body += f'<rect width="{W}" height="{H}" fill="url(#gB)">{anim("opacity",[(0,1),(FAULT,1),(FAULT+0.3,0.2),(HEAL,0.2),(HEAL+1.5,1)])}</rect>'
    body += f'<rect width="{W}" height="{H}" fill="url(#gG)" opacity="0">{appear(STAMP,HEAL+1,0.8)}</rect>'
    # stars
    for i in range(46):
        x, y, r = random.randint(8, 992), random.randint(8, 440), random.choice([0.8, 1, 1.4])
        body += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity="0.15"><animate attributeName="opacity" values="0.05;0.6;0.05" dur="{2+random.random()*5:.1f}s" begin="{random.random()*4:.1f}s" repeatCount="indefinite"/></circle>'
    # code rain at the edges
    for col, x in enumerate((18, 40, 62, 938, 960, 982)):
        rows = "".join(f'<tspan x="{x}" dy="13">{random.choice("01")}</tspan>' for _ in range(60))
        body += f'<text y="0" font-family="{MONO}" font-size="11" fill="{GREEN}" opacity="0.11" text-anchor="middle" xml:space="preserve">{rows}<animateTransform attributeName="transform" type="translate" from="0 -200" to="0 {200+random.randint(0,60)}" dur="{9+col*1.7:.1f}s" repeatCount="indefinite"/></text>'

    # ----- shaking content group -----
    sh = [(0, "0,0"), (FAULT - 0.01, "0,0")]
    jit = [(-7, 4), (6, -5), (-5, -3), (4, 5), (-3, 2), (2, -2), (-1, 1), (0, 0)]
    for i, (dx, dy) in enumerate(jit):
        sh.append((FAULT + i * 0.09, f"{dx},{dy}"))
    sh += [(FAULT + 1.0, "0,0")]
    body += f'<g>{anim("transform", sh, tag="animateTransform", extra=chr(116)+"ype="+chr(34)+"translate"+chr(34))}'

    # --- HUD bar ---
    body += f'<circle cx="52" cy="50" r="5" fill="{GREEN}">{color_tl("fill", GREEN, [(FAULT, HEAL, RED)])}<animate attributeName="r" values="5;7;5" dur="1.4s" repeatCount="indefinite"/></circle>'
    body += f'<text x="68" y="55" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{MUTED}">chaos run 1121 · 5 agents · live</text>'
    for s in range(int(T)):
        body += f'<text x="952" y="55" text-anchor="end" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{MUTED}" opacity="0">T+00:{s:02d}{vis(s, s+1)}</text>'

    # --- name / tagline / sub ---
    nm = lambda x, fill, extra="": f'<text x="{x}" y="170" font-family="{SANS}" font-size="96" font-weight="800" letter-spacing="-3" fill="{fill}" {extra}>Aryan Raj</text>'
    body += f'<g clip-path="url(#wName)">{nm(46,"url(#nm)")}</g>'
    body += f'<g clip-path="url(#nameText)"><rect x="-300" y="60" width="160" height="140" fill="url(#shine)" transform="skewX(-20)">{anim("x",[(0,-300),(2.4,-300),(3.6,1100),(11,1100),(11.01,-300),(24,-300),(25.2,1100),(T,1100)])}</rect></g>'
    # glitch twins (fault, heal, loop end)
    for dx, col in ((6, RED), (-6, "#39c5ff")):
        body += f'<g opacity="0">{nm(46+dx,col)}{anim("opacity",[(0,0),(FAULT,0),(FAULT+0.02,0.8),(FAULT+0.12,0),(FAULT+0.2,0.6),(FAULT+0.3,0),(FAULT+0.5,0.7),(FAULT+0.6,0),(STAMP,0),(STAMP+0.02,0.7),(STAMP+0.1,0),(33.4,0),(33.45,0.7),(33.55,0),(33.7,0.5),(33.78,0)])}</g>'
    body += f'<g opacity="0">{nm(46,RED)}{anim("opacity",[(0,0),(FAULT,0),(FAULT+0.1,0.35),(FAULT+0.5,0.1),(FAULT+0.9,0.35),(BREAK,0.15),(SPAWN,0)])}</g>'
    body += f'<g clip-path="url(#wTag)"><text x="48" y="214" font-family="{SANS}" font-size="25" fill="#c9d1d9">I build AI systems, then I try to break them.</text></g>'
    body += f'<g clip-path="url(#wSub)"><text x="48" y="246" font-family="{SANS}" font-size="15" fill="{MUTED}">LLM infrastructure · agent reliability · machine learning   |   MISN Lab, IIT Delhi   |   New Delhi</text></g>'
    body += f'<rect x="40" y="86" width="4" height="96" fill="{GREEN}" opacity="0">{appear(0.6,2.4,0.1)}{anim("x",[(0,40),(0.6,40),(2.3,660),(T,660)])}</rect>'

    # --- pipeline ---
    for a, b in zip(XS, XS[1:]):
        body += f'<line x1="{a+24}" y1="{NY}" x2="{b-24}" y2="{NY}" stroke="{LINE}" stroke-width="2" opacity="0">{appear(4.2,34.5,0.6)}</line>'
    arc = f"M{XS[1]},{NY-24} C{XS[1]+90},{NY-100} {XS[3]-90},{NY-100} {XS[3]},{NY-24}"
    body += f'<path d="{arc}" fill="none" stroke="{GREEN}" stroke-width="2" stroke-dasharray="6 7" opacity="0">{appear(BREAK,HEAL,0.4)}<animate attributeName="stroke-dashoffset" from="26" to="0" dur="1s" repeatCount="indefinite"/></path>'
    for i, (x, lb) in enumerate(zip(XS, LABELS)):
        t_in = 4.4 + i * 0.25
        if i == 2:
            st = color_tl("stroke", LINE, [(FAULT, HEAL, RED), (HEAL, HEAL + 1.2, GREEN)])
            fl = color_tl("fill", PANEL, [(FAULT, HEAL, "#3d1418")])
        else:
            st, fl = "", ""
        body += f'<g opacity="0">{appear(t_in,34.6,0.4)}<rect x="{x-24}" y="{NY-24}" width="48" height="48" rx="12" fill="{PANEL}" stroke="{LINE}" stroke-width="2">{st}{fl}</rect>'
        body += f'<text x="{x}" y="{NY+5}" text-anchor="middle" font-family="{MONO}" font-size="14" font-weight="700" fill="{TEXT}">A{i+1}{anim("opacity",[(0,1),(FAULT,1),(FAULT+0.1,0),(HEAL,0),(HEAL+0.3,1)]) if i==2 else ""}</text>'
        if i == 2:
            body += f'<text x="{x}" y="{NY+8}" text-anchor="middle" font-family="{SANS}" font-size="26" font-weight="800" fill="{RED}" opacity="0">✕{vis(FAULT+0.1,HEAL)}</text>'
        body += f'<text x="{x}" y="{NY+46}" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="1" fill="{MUTED}">{lb}</text></g>'
    # traffic: normal
    pth = f"M{XS[0]+24},{NY} L{XS[4]-24},{NY}"
    body += f'<g opacity="0">{anim("opacity",[(0,0),(5.6,0),(5.7,1),(FAULT-0.1,1),(FAULT,0),(HEAL+0.3,0),(HEAL+0.4,1),(34.6,1),(34.8,0)])}'
    for i in range(6):
        body += f'<circle r="4.5" fill="{BLUE}"><animateMotion dur="4.2s" begin="-{i*0.7:.1f}s" repeatCount="indefinite" path="{pth}"/></circle>'
    body += '</g>'
    # traffic: stalled at A3
    body += f'<g opacity="0">{vis(FAULT+0.1,HEAL)}'
    for i in range(6):
        body += f'<circle cx="{458-i*11}" cy="{NY}" r="4.5" fill="{RED}"><animate attributeName="opacity" values="1;0.3;1" dur="{0.5+i*0.13:.2f}s" repeatCount="indefinite"/></circle>'
    body += '</g>'
    # traffic: reroute via the fallback agent
    pr = f"M{XS[1]},{NY-24} C{XS[1]+90},{NY-100} {XS[3]-90},{NY-100} {XS[3]},{NY-24} L{XS[3]},{NY} L{XS[4]-24},{NY}"
    body += f'<g opacity="0">{appear(SPAWN+0.5,HEAL,0.3)}'
    for i in range(5):
        body += f'<circle r="4.5" fill="{GREEN}"><animateMotion dur="4.4s" begin="-{i*0.88:.2f}s" repeatCount="indefinite" path="{pr}"/></circle>'
    body += '</g>'

    # --- explosion ---
    body += f'<circle cx="{XS[2]}" cy="{NY}" r="24" fill="none" stroke="{RED}" stroke-width="3" opacity="0">{anim("r",[(0,24),(FAULT,24),(FAULT+1.3,230),(T,230)])}{anim("opacity",[(0,0),(FAULT,0),(FAULT+0.02,0.95),(FAULT+1.3,0),(T,0)])}</circle>'
    body += f'<circle cx="{XS[2]}" cy="{NY}" r="24" fill="none" stroke="#fff" stroke-width="2" opacity="0">{anim("r",[(0,24),(FAULT+0.15,24),(FAULT+1.0,150),(T,150)])}{anim("opacity",[(0,0),(FAULT+0.15,0),(FAULT+0.17,0.8),(FAULT+1.0,0),(T,0)])}</circle>'
    for i in range(30):
        ang = random.random() * 2 * math.pi
        dist = random.randint(70, 260)
        dx, dy = math.cos(ang) * dist, math.sin(ang) * dist - 40
        sz = random.choice([3, 4, 5, 6])
        col = random.choice([RED, "#ffa657", "#fff", AMBER])
        body += (f'<rect x="{XS[2]-sz/2}" y="{NY-sz/2}" width="{sz}" height="{sz}" fill="{col}" opacity="0">'
                 f'{anim("transform",[(0,"0,0"),(FAULT,"0,0"),(FAULT+1.5,f"{dx:.0f},{dy+60:.0f}"),(T,f"{dx:.0f},{dy+60:.0f}")],tag="animateTransform",extra="type="+chr(34)+"translate"+chr(34))}'
                 f'{anim("opacity",[(0,0),(FAULT,0),(FAULT+0.03,1),(FAULT+1.5,0),(T,0)])}</rect>')

    # --- lightning ---
    bolt = "M522,-10 L489,64 L513,112 L476,176 L506,236 L482,300 L500,350"
    body += f'<path d="{bolt}" fill="none" stroke="{RED}" stroke-width="10" stroke-linejoin="round" opacity="0" filter="url(#blur)">{anim("opacity",[(0,0),(FAULT-0.12,0),(FAULT-0.1,0.9),(FAULT-0.04,0),(FAULT,0.9),(FAULT+0.12,0),(FAULT+0.2,0.7),(FAULT+0.3,0)])}</path>'
    body += f'<path d="{bolt}" fill="none" stroke="#fff" stroke-width="3" stroke-linejoin="round" opacity="0">{anim("opacity",[(0,0),(FAULT-0.12,0),(FAULT-0.1,1),(FAULT-0.04,0),(FAULT,1),(FAULT+0.12,0),(FAULT+0.2,1),(FAULT+0.3,0)])}</path>'
    defs += '<filter id="blur"><feGaussianBlur stdDeviation="6"/></filter>'

    # --- fallback agent (the companion) ---
    body += f'<g transform="translate({XS[2]},{NY-66})"><g opacity="0">{appear(SPAWN,HEAL+0.4,0.2)}'
    body += f'<g>{anim("transform",[(0,"0"),(SPAWN,"0"),(SPAWN+0.25,"1.35"),(SPAWN+0.5,"0.9"),(SPAWN+0.7,"1"),(HEAL,"1"),(HEAL+0.5,"0")],tag="animateTransform",extra="type="+chr(34)+"scale"+chr(34))}'
    body += f'<g><animateTransform attributeName="transform" type="translate" values="0,0;0,-5;0,0" dur="2.4s" repeatCount="indefinite"/>{sprite(2.5, GREEN)}</g></g></g></g>'
    body += f'<circle cx="0" cy="0" r="10" fill="none" stroke="{GREEN}" stroke-width="2" opacity="0" transform="translate({XS[2]},{NY-66})">{anim("r",[(0,10),(SPAWN,10),(SPAWN+0.9,90),(T,90)])}{anim("opacity",[(0,0),(SPAWN,0),(SPAWN+0.02,0.9),(SPAWN+0.9,0),(T,0)])}</circle>'
    body += f'<text x="{XS[2]+58}" y="{NY-92}" font-family="{MONO}" font-size="11" letter-spacing="1" fill="{GREEN}" opacity="0">fallback agent{appear(SPAWN+0.6,HEAL,0.3)}</text>'

    # --- stamp ---
    body += (f'<g transform="translate(822,284) rotate(-9)"><g opacity="0">{appear(STAMP,HEAL+0.2,0.05)}'
             f'<g>{anim("transform",[(0,"3"),(STAMP,"3"),(STAMP+0.16,"0.92"),(STAMP+0.3,"1"),(T,"1")],tag="animateTransform",extra="type="+chr(34)+"scale"+chr(34))}'
             f'<rect x="-130" y="-30" width="260" height="60" rx="10" fill="{BG}" fill-opacity="0.85" stroke="{GREEN}" stroke-width="4"/><rect x="-122" y="-22" width="244" height="44" rx="6" fill="none" stroke="{GREEN}" stroke-width="1.5" opacity="0.6"/>'
             f'<text x="0" y="9" text-anchor="middle" font-family="{SANS}" font-size="30" font-weight="900" letter-spacing="3" fill="{GREEN}">FAILED SAFE</text></g></g></g>')

    body += '</g>'  # end shake group

    # --- overlays (not shaken) ---
    body += f'<rect width="{W}" height="{H}" fill="url(#gR)" opacity="0">{anim("opacity",[(0,0),(FAULT,0),(FAULT+0.2,0.9),(FAULT+0.6,0.4),(FAULT+1.0,0.9),(BREAK,0.5),(BREAK+1,0.8),(SPAWN,0.5),(STAMP,0.15),(STAMP+0.6,0)])}</rect>'
    body += f'<rect width="{W}" height="{H}" fill="#fff" opacity="0">{anim("opacity",[(0,0),(FAULT-0.1,0),(FAULT-0.08,0.5),(FAULT+0.05,0),(FAULT+0.18,0.25),(FAULT+0.35,0)])}</rect>'
    body += f'<rect x="-300" y="0" width="300" height="{H}" fill="url(#sweepG)">{anim("x",[(0,-300),(STAMP,-300),(STAMP+1.6,1100),(T,1100)])}</rect>'
    body += f'<rect x="-300" y="0" width="300" height="{H}" fill="url(#sweepG)">{anim("x",[(0,-300),(HEAL,-300),(HEAL+1.6,1100),(T,1100)])}</rect>'

    # --- bottom: separator, logs, HUD ---
    body += f'<line x1="40" y1="452" x2="960" y2="452" stroke="{LINE}"/>'
    logs = [(5.4, "[ ok ]", "run started · 5 agents healthy", GREEN), (FAULT + 0.2, "[ !! ]", "provider outage injected at A3", RED),
            (BREAK, "[ .. ]", "circuit breaker OPEN, traffic rerouted", AMBER), (SPAWN + 0.2, "[ ok ]", "fallback agent spawned and verified", GREEN),
            (STAMP, "[ ok ]", "verdict: FAILED SAFE · no silent errors", GREEN)]
    for i, (t0, tag, msg, col) in enumerate(logs):
        y = 488 + i * 25
        defs += wipe_clip(f"lg{i}", 48, y - 16, 440, 22, t0, t0 + 1.0, tend=HEAL + 0.3)
        body += f'<g clip-path="url(#lg{i})"><text x="48" y="{y}" xml:space="preserve" font-family="{MONO}" font-size="13.5"><tspan fill="{col}">{tag}</tspan><tspan fill="#c9d1d9">  {esc(msg)}</tspan></text></g>'
    body += f'<rect x="540" y="466" width="420" height="124" rx="10" fill="{PANEL}" stroke="{LINE}"/>'
    body += f'<text x="560" y="490" font-family="{MONO}" font-size="11" letter-spacing="3" fill="{MUTED}">SYSTEM STATUS</text>'
    rows = [("GATEWAY", [("UP", GREEN, 0, FAULT), ("DOWN", RED, FAULT, HEAL), ("UP", GREEN, HEAL, T)]),
            ("BREAKER", [("CLOSED", GREEN, 0, FAULT), ("TRIPPING", AMBER, FAULT, BREAK), ("OPEN", AMBER, BREAK, HEAL), ("CLOSED", GREEN, HEAL, T)]),
            ("FALLBACK", [("standby", MUTED, 0, SPAWN), ("ENGAGED", GREEN, SPAWN, HEAL), ("standby", MUTED, HEAL, T)]),
            ("VERDICT", [("pending", MUTED, 0, STAMP), ("FAILED SAFE ✓", GREEN, STAMP, HEAL), ("all clear", GREEN, HEAL, T)])]
    for i, (lab, items) in enumerate(rows):
        y = 516 + i * 21
        body += f'<text x="560" y="{y}" font-family="{MONO}" font-size="12.5" fill="{MUTED}">{lab}</text>'
        for txt, col, t0, t1 in items:
            op = anim("opacity", [(0, 0), (t0, 0), (t0 + 0.01, 1), (t1, 1), (t1 + 0.01, 0), (T, 0)]) if t0 > 0 else anim("opacity", [(0, 1), (t1, 1), (t1 + 0.01, 0), (T, 0)])
            body += f'<text x="700" y="{y}" font-family="{MONO}" font-size="12.5" font-weight="700" fill="{col}" opacity="0">{esc(txt)}{op}</text>'
    # ticker
    phrase = "LLM GATEWAYS  ✦  AGENT RELIABILITY  ✦  CHAOS TESTING  ✦  RAG  ✦  PROMPT-INJECTION DEFENSE  ✦  GRAPH NEURAL NETS  ✦  MCP  ✦  COST-AWARE AI  ✦  "
    TW = 1500
    body += (f'<g clip-path="url(#tk)"><g><animateTransform attributeName="transform" type="translate" from="0 0" to="-{TW} 0" dur="40s" repeatCount="indefinite"/>'
             + "".join(f'<text x="{k*TW}" y="614" textLength="{TW}" lengthAdjust="spacing" xml:space="preserve" font-family="{MONO}" font-size="11" fill="{MUTED}">{esc(phrase)}</text>' for k in range(3)) + '</g></g>')
    # boot / loop fade
    body += f'<rect width="{W}" height="{H}" fill="{BG}">{anim("opacity",[(0,1),(0.5,0),(35.0,0),(35.9,1),(T,1)])}</rect>'
    body += f'<g opacity="0" font-family="{MONO}" font-size="13" fill="{GREEN}"><text x="48" y="330">&gt; booting 5 agents...</text>{anim("opacity",[(0,0),(0.05,1),(0.55,1),(0.7,0),(T,0)])}</g>'

    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>{defs}</defs>'
           f'<g clip-path="url(#card)">{body}</g>'
           f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="none" stroke="{LINE}" stroke-width="2"/></svg>')
    return svg


open(os.path.join(OUT, "hero.svg"), "w", encoding="utf-8").write(build())
print("hero ok", os.path.getsize(os.path.join(OUT, "hero.svg")) // 1024, "KB")
