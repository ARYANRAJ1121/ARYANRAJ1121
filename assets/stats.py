"""Builds stats.svg and creature.svg from live GitHub data.
Usage: python assets/stats.py USER OUTDIR   (GITHUB_TOKEN recommended)
Runs daily in .github/workflows/snake.yml."""
import json, os, sys, html, math, random, datetime as dt, urllib.request
from collections import Counter

user, outdir = sys.argv[1], sys.argv[2]
os.makedirs(outdir, exist_ok=True)
tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
esc = lambda t: html.escape(str(t), quote=True)


def call(url, data=None):
    h = {"User-Agent": "profile-stats", "Accept": "application/vnd.github+json"}
    if tok:
        h["Authorization"] = f"Bearer {tok}"
    return json.load(urllib.request.urlopen(urllib.request.Request(url, data=data, headers=h), timeout=40))


def gql(q):
    return call("https://api.github.com/graphql", json.dumps({"query": q}).encode())["data"]


# ---------------- data ----------------
u = call(f"https://api.github.com/users/{user}")
repos, p = [], 1
while True:
    b = call(f"https://api.github.com/users/{user}/repos?per_page=100&page={p}")
    repos += b
    p += 1
    if len(b) < 100:
        break
own = [r for r in repos if not r["fork"]]
stars = sum(r["stargazers_count"] for r in own)

LANG_COLORS = {"Python": "#3572A5", "Jupyter Notebook": "#DA5B0B", "Java": "#b07219", "JavaScript": "#f1e05a", "TypeScript": "#3178c6",
               "HTML": "#e34c26", "CSS": "#663399", "C++": "#f34b7d", "C": "#555555", "Shell": "#89e051", "PowerShell": "#012456", "Go": "#00ADD8"}
share = Counter()
for r in own:
    try:
        lg = call(f"https://api.github.com/repos/{user}/{r['name']}/languages")
    except Exception:
        continue
    tot = sum(lg.values())
    for k, v in lg.items():  # every repo counts equally, so one huge HTML repo cannot dominate
        share[k] += v / tot if tot else 0
langs = share.most_common(6)
ltot = sum(v for _, v in langs) or 1

created = u["created_at"][:4]
years, lifetime, days_all = [], 0, []
try:
    years = gql('{user(login:"%s"){contributionsCollection{contributionYears}}}' % user)["user"]["contributionsCollection"]["contributionYears"]
    for y in sorted(years):
        d = gql('{user(login:"%s"){contributionsCollection(from:"%s-01-01T00:00:00Z",to:"%s-12-31T23:59:59Z"){contributionCalendar{totalContributions weeks{contributionDays{contributionCount date}}}}}}' % (user, y, y))
        cal = d["user"]["contributionsCollection"]["contributionCalendar"]
        lifetime += cal["totalContributions"]
        days_all += [(x["date"], x["contributionCount"]) for wk in cal["weeks"] for x in wk["contributionDays"]]
except Exception as e:
    print("contrib fetch failed", e)
days_all = sorted(set(days_all))
today = dt.date.today().isoformat()
days_all = [d for d in days_all if d[0] <= today]
run = longest = 0
longest_end = None
for date, n in days_all:
    run = run + 1 if n else 0
    if run > longest:
        longest, longest_end = run, date
cur = 0
for date, n in reversed(days_all):
    if n:
        cur += 1
    elif date == today:
        continue
    else:
        break
since = dt.date.today() - dt.timedelta(days=364)
last_year = [(d, n) for d, n in days_all if d >= since.isoformat()]
year_total = sum(n for _, n in last_year)
try:
    q = '{user(login:"%s"){contributionsCollection{totalCommitContributions totalPullRequestContributions}}}' % user
    cc = gql(q)["user"]["contributionsCollection"]
    commits_year, prs_year = cc["totalCommitContributions"], cc["totalPullRequestContributions"]
except Exception:
    commits_year = prs_year = 0
try:
    merged = call(f"https://api.github.com/search/issues?q=author:{user}+is:pr+is:merged&per_page=1")["total_count"]
except Exception:
    merged = 0

BG, PANEL, LINE, TEXT, MUTED = "#0d1117", "#161b22", "#30363d", "#e6edf3", "#8b949e"
BLUE, GREEN, RED, AMBER = "#58a6ff", "#3fb950", "#f85149", "#d29922"
SANS = "-apple-system, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Consolas, 'Liberation Mono', monospace"
fmt = lambda v: f"{v:,}"


def fdate(s):
    return dt.date.fromisoformat(s).strftime("%b %-d") if os.name != "nt" else dt.date.fromisoformat(s).strftime("%b %d").replace(" 0", " ")


# ---------------- stats card ----------------
def stats_card():
    since_txt = f"Since {created}"
    big = [(fmt(lifetime), "Total contributions", since_txt), (str(cur), "Current streak", "days in a row" if cur else "No streak right now"),
           (str(longest), "Longest streak", f"ended {fdate(longest_end)}" if longest_end else "")]
    s = ""
    for i, (v, l, sub) in enumerate(big):
        cx = 170 + i * 330
        s += f'<text x="{cx}" y="76" text-anchor="middle" font-family="{SANS}" font-size="44" font-weight="700" fill="{TEXT}">{v}</text>'
        s += f'<text x="{cx}" y="106" text-anchor="middle" font-family="{SANS}" font-size="16" font-weight="600" fill="{BLUE if i==1 else "#c9d1d9"}">{l}</text>'
        s += f'<text x="{cx}" y="128" text-anchor="middle" font-family="{SANS}" font-size="13" fill="{MUTED}">{sub}</text>'
        if i:
            s += f'<line x1="{cx-165}" y1="44" x2="{cx-165}" y2="132" stroke="{LINE}"/>'
    s += f'<line x1="40" y1="156" x2="960" y2="156" stroke="{LINE}"/>'
    s += f'<text x="40" y="196" font-family="{SANS}" font-size="19" font-weight="700" fill="{TEXT}">GitHub activity</text>'
    rows = [("Contributions (last year)", year_total), ("Commits (last year)", commits_year), ("Merged pull requests", merged), ("Public repositories", u["public_repos"]), ("Stars earned", stars)]
    for i, (k, v) in enumerate(rows):
        y = 232 + i * 31
        s += f'<text x="40" y="{y}" font-family="{SANS}" font-size="15" fill="#c9d1d9">{k}</text><text x="470" y="{y}" text-anchor="end" font-family="{SANS}" font-size="15" font-weight="700" fill="{TEXT}">{fmt(v)}</text>'
    s += f'<line x1="520" y1="176" x2="520" y2="372" stroke="{LINE}"/>'
    s += f'<text x="560" y="196" font-family="{SANS}" font-size="19" font-weight="700" fill="{TEXT}">Top languages</text>'
    s += f'<rect x="560" y="214" width="400" height="9" rx="4.5" fill="#21262d"/>'
    x = 560
    clip = '<clipPath id="lb"><rect x="560" y="214" width="400" height="9" rx="4.5"/></clipPath><g clip-path="url(#lb)">'
    leg = ""
    for i, (n, v) in enumerate(langs):
        wd = 400 * v / ltot
        col = LANG_COLORS.get(n, "#8b949e")
        clip += f'<rect x="{x:.1f}" y="214" width="{wd+0.5:.1f}" height="9" fill="{col}"/>'
        x += wd
        lx, ly = 560 + (i % 2) * 205, 252 + (i // 2) * 30
        leg += f'<circle cx="{lx+5}" cy="{ly-5}" r="5" fill="{col}"/><text x="{lx+18}" y="{ly}" font-family="{SANS}" font-size="14" fill="#c9d1d9">{esc(n)} <tspan fill="{MUTED}">{100*v/ltot:.1f}%</tspan></text>'
    s += clip + "</g>" + leg
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 400" width="1000" height="400">
<rect x="1" y="1" width="998" height="398" rx="14" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>{s}</svg>'''


open(os.path.join(outdir, "stats.svg"), "w", encoding="utf-8").write(stats_card())

# ---------------- companion creature ----------------
TIERS = [(0, "Egg"), (40, "Spark"), (120, "Bot"), (300, "Agent"), (600, "Sentinel"), (1000, "Architect")]
stage = max(i for i, (t, _) in enumerate(TIERS) if year_total >= t)
sname = TIERS[stage][1]
nxt = TIERS[stage + 1] if stage + 1 < len(TIERS) else None
top_lang = langs[0][0] if langs else "Python"
ACC = LANG_COLORS.get(top_lang, BLUE)
CELL = 9
rects = []  # (x,y,w,h,fill, opacity)


def R(x, y, w, h, fill, o=1):
    return f'<rect x="{x*CELL}" y="{y*CELL}" width="{w*CELL}" height="{h*CELL}" fill="{fill}" opacity="{o}"/>'


BODY, SHADE, DARK = "#c9d1d9", "#8b949e", "#0d1117"


def sprite():
    s = ""
    if stage == 0:  # egg
        rows = [(12, 4), (10, 8), (8, 12), (7, 14), (6, 16), (6, 16), (6, 16), (6, 16), (7, 14), (8, 12), (10, 8)]
        for i, (x, wd) in enumerate(rows):
            s += R(x, 6 + i, wd, 1, BODY)
        s += R(10, 11, 2, 1, DARK) + R(12, 12, 2, 1, DARK) + R(14, 11, 2, 1, DARK) + R(16, 12, 2, 1, DARK)
        s += f'<g><animate attributeName="opacity" values="1;0.2;1" dur="1.5s" repeatCount="indefinite"/>{R(12,14,4,1,ACC)}</g>'
        return s
    # legs / thruster
    if stage in (3,):
        s += R(9, 27, 4, 3, SHADE) + R(15, 27, 4, 3, SHADE) + R(8, 29, 5, 1, BODY) + R(15, 29, 5, 1, BODY)
    if stage >= 4:
        s += f'<g><animate attributeName="opacity" values="1;0.55;1" dur="0.35s" repeatCount="indefinite"/>{R(11,27,6,2,"#ffa657")}{R(12,29,4,2,"#f85149")}</g>'
    # wings (Architect)
    if stage >= 5:
        for sgn, x0 in ((-1, 3), (1, 25)):
            for k in range(5):
                xx = x0 + sgn * k * 2 - (0 if sgn > 0 else 2)
                s += R(xx, 14 - k * 2 + 4, 2, 6 + k * 2, ACC, 0.25 + 0.1 * (4 - k))
    # body
    if stage >= 2:
        s += R(8, 17, 12, 9, BODY) + R(8, 24, 12, 2, SHADE)
        s += R(11, 19, 6, 4, DARK)
        s += f'<g><animate attributeName="opacity" values="1;0.25;1;1" keyTimes="0;0.15;0.3;1" dur="1.2s" repeatCount="indefinite"/>{R(13,20,2,2,ACC)}</g>'
    if stage >= 3:
        s += f'<g><animateTransform attributeName="transform" type="rotate" values="-4 {5*CELL} {18*CELL};4 {5*CELL} {18*CELL};-4 {5*CELL} {18*CELL}" dur="3s" repeatCount="indefinite"/>{R(4,18,3,7,BODY)}{R(4,25,3,2,SHADE)}</g>'
        s += f'<g><animateTransform attributeName="transform" type="rotate" values="4 {23*CELL} {18*CELL};-4 {23*CELL} {18*CELL};4 {23*CELL} {18*CELL}" dur="3s" repeatCount="indefinite"/>{R(21,18,3,7,BODY)}{R(21,25,3,2,SHADE)}</g>'
    if stage >= 4:
        s += R(3, 16, 5, 2, ACC) + R(20, 16, 5, 2, ACC)
    # head
    s += R(7, 4, 14, 12, BODY) + R(6, 5, 16, 10, BODY) + R(7, 14, 14, 2, SHADE)
    if stage >= 2:
        s += R(4, 8, 2, 4, SHADE) + R(22, 8, 2, 4, SHADE)
        s += R(13, 1, 2, 3, SHADE)
        s += f'<g><animate attributeName="opacity" values="1;0.2;1" dur="1.6s" repeatCount="indefinite"/>{R(12,0,4,2,ACC)}</g>'
    s += R(8, 7, 12, 6, DARK)
    for ex in (10, 16):
        s += (f'<rect x="{ex*CELL}" y="{8*CELL}" width="{2*CELL}" height="{3*CELL}" fill="{ACC}">'
              f'<animate attributeName="height" values="{3*CELL};{3*CELL};{CELL//3};{3*CELL};{3*CELL}" keyTimes="0;0.9;0.93;0.96;1" dur="4s" repeatCount="indefinite"/>'
              f'<animate attributeName="y" values="{8*CELL};{8*CELL};{9*CELL+3};{8*CELL};{8*CELL}" keyTimes="0;0.9;0.93;0.96;1" dur="4s" repeatCount="indefinite"/></rect>')
    s += R(12, 14, 4, 1, ACC, 0.7)
    if stage >= 5:
        s += f'<ellipse cx="{14*CELL}" cy="{-1*CELL}" rx="{9*CELL}" ry="{2*CELL}" fill="none" stroke="{AMBER}" stroke-width="3"><animate attributeName="opacity" values="1;0.5;1" dur="2s" repeatCount="indefinite"/></ellipse>'
    return s


# ground silhouette from weekly contributions
weeks = [0] * 52
for i, (d, n) in enumerate(last_year[-364:]):
    weeks[min(i // 7, 51)] += n
mx = max(weeks) or 1
sky = ""
for i, wv in enumerate(weeks):
    h = 14 + 120 * wv / mx
    sky += f'<rect x="{20+i*10:.1f}" y="{360-h:.1f}" width="7" height="{h:.1f}" rx="2" fill="{ACC if i==51 else BLUE}" opacity="{0.9 if i==51 else 0.08+0.12*wv/mx:.2f}"/>'

quotes = ["all tests passing.", "break it first, then ship it.", "fail safe, not silent.", f"{year_total} contributions. keep going.", "spawning another agent..."]
qs = ""
for i, qt in enumerate(quotes):
    a, b2 = i / len(quotes), (i + 1) / len(quotes)
    qs += f'<text x="0" y="0" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{TEXT}" opacity="0">{esc(qt)}<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;{a:.3f};{a+0.02:.3f};{b2-0.03:.3f};{b2-0.01:.3f};1" dur="15s" repeatCount="indefinite"/></text>'

drones = ""
for i in range(max(0, stage - 1)):
    rx, ry = 105 + i * 6, 62 + i * 6
    path = f"M{-rx},0 a{rx},{ry} 0 1,0 {2*rx},0 a{rx},{ry} 0 1,0 {-2*rx},0"
    drones += (f'<g><animateMotion dur="{9+i*3}s" begin="-{i*2.5}s" repeatCount="indefinite" path="{path}"/>'
               f'<rect x="-5" y="-5" width="10" height="10" fill="{BG}" stroke="{[GREEN, AMBER, "#a371f7", RED][i % 4]}" stroke-width="2"/><rect x="-2" y="-2" width="4" height="4" fill="{[GREEN, AMBER, "#a371f7", RED][i % 4]}"/></g>')

random.seed(3)
parts = "".join(f'<rect x="{random.randint(40,470)}" y="{random.randint(120,340)}" width="3" height="3" fill="{ACC}" opacity="0"><animate attributeName="opacity" values="0;0.8;0" dur="{3+random.random()*4:.1f}s" begin="{random.random()*5:.1f}s" repeatCount="indefinite"/><animate attributeName="y" values="{random.randint(240,340)};{random.randint(60,150)}" dur="{3+random.random()*4:.1f}s" begin="{random.random()*5:.1f}s" repeatCount="indefinite"/></rect>' for _ in range(14))

# right column
pct = 100 if not nxt else min(1, (year_total - TIERS[stage][0]) / (nxt[0] - TIERS[stage][0]))
bar_w = 400
right = f'<text x="560" y="62" font-family="{MONO}" font-size="12" letter-spacing="3" fill="{MUTED}">COMPANION · EVOLVES WITH YOUR COMMITS</text>'
right += f'<text x="560" y="116" font-family="{SANS}" font-size="38" font-weight="800" fill="{TEXT}">{esc(sname)}</text>'
right += f'<text x="{560+len(sname)*22+16}" y="116" font-family="{MONO}" font-size="14" fill="{ACC}">stage {stage}/5</text>'
right += f'<text x="560" y="146" font-family="{SANS}" font-size="15" fill="{MUTED}">Fuelled by {year_total:,} contributions this year. Grows a part every tier.</text>'
right += f'<rect x="560" y="172" width="{bar_w}" height="12" rx="6" fill="#21262d"/><rect x="560" y="172" width="0" height="12" rx="6" fill="{ACC}"><animate attributeName="width" from="0" to="{bar_w*pct:.1f}" dur="1.6s" fill="freeze"/></rect>'
nxt_txt = f"{nxt[0]-year_total:,} more to reach {nxt[1]}" if nxt else "Max evolution reached"
right += f'<text x="560" y="206" font-family="{MONO}" font-size="12.5" fill="{MUTED}">XP {year_total:,}{(" / " + str(nxt[0])) if nxt else ""}   ·   {esc(nxt_txt)}</text>'
mods = [("agents spawned", max(0, stage - 1)), ("merged PRs", merged), ("current streak", f"{cur}d"), ("longest streak", f"{longest}d")]
for i, (k, v) in enumerate(mods):
    x = 560 + i * 102
    right += f'<text x="{x}" y="258" font-family="{SANS}" font-size="28" font-weight="700" fill="{TEXT}">{v}</text><text x="{x}" y="278" font-family="{SANS}" font-size="12" fill="{MUTED}">{k}</text>'
right += f'<text x="560" y="318" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{MUTED}">MODULES LOADED</text>'
x = 560
for n, v in langs[:4]:
    col = LANG_COLORS.get(n, "#8b949e")
    wd = 22 + len(n) * 6.8
    right += f'<rect x="{x}" y="330" width="{wd}" height="24" rx="12" fill="{col}" fill-opacity="0.15" stroke="{col}" stroke-opacity="0.7"/><text x="{x+wd/2}" y="346" text-anchor="middle" font-family="{SANS}" font-size="12" fill="#c9d1d9">{esc(n)}</text>'
    x += wd + 8

creature = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 400" width="1000" height="400">
<defs><radialGradient id="glow" cx="0.28" cy="0.5" r="0.4"><stop offset="0" stop-color="{ACC}" stop-opacity="0.2"/><stop offset="1" stop-color="{ACC}" stop-opacity="0"/></radialGradient>
<clipPath id="cl"><rect x="1" y="1" width="998" height="398" rx="14"/></clipPath></defs>
<g clip-path="url(#cl)"><rect width="1000" height="400" fill="{PANEL}"/><rect width="1000" height="400" fill="url(#glow)"/>
{sky}{parts}
<ellipse cx="270" cy="352" rx="90" ry="9" fill="#000" opacity="0.45"><animate attributeName="rx" values="90;74;90" dur="3.2s" repeatCount="indefinite"/></ellipse>
<g transform="translate(270,200)">{drones}</g>
<g transform="translate(270,70)"><g transform="translate(0,0)"><rect x="-120" y="-34" width="240" height="30" rx="8" fill="{BG}" stroke="{LINE}"/><path d="M-6,-4 l6,8 l6,-8z" fill="{BG}" stroke="{LINE}"/><g transform="translate(0,-14)">{qs}</g></g></g>
<g transform="translate(144,112)"><animateTransform attributeName="transform" type="translate" values="144,112;144,102;144,112" dur="3.2s" repeatCount="indefinite"/>{sprite()}</g>
{right}</g>
<rect x="1" y="1" width="998" height="398" rx="14" fill="none" stroke="{LINE}" stroke-width="2"/></svg>'''
open(os.path.join(outdir, "creature.svg"), "w", encoding="utf-8").write(creature)
print("ok", "stage", stage, sname, "year", year_total, "life", lifetime, "streak", cur, longest, "merged", merged, [n for n, _ in langs])
