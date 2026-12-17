"""Builds stats.svg from the GitHub API. Usage: python assets/stats.py USER OUTFILE  (GITHUB_TOKEN optional)"""
import json, os, sys, urllib.request
from collections import Counter
user, out = sys.argv[1], sys.argv[2]
tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
def call(url, data=None):
    h = {"User-Agent": "stats", "Accept": "application/vnd.github+json"}
    if tok: h["Authorization"] = f"Bearer {tok}"
    r = urllib.request.Request(url, data=data, headers=h)
    return json.load(urllib.request.urlopen(r, timeout=30))
u = call(f"https://api.github.com/users/{user}")
repos, p = [], 1
while True:
    b = call(f"https://api.github.com/users/{user}/repos?per_page=100&page={p}"); repos += b; p += 1
    if len(b) < 100: break
own = [r for r in repos if not r["fork"]]
stars = sum(r["stargazers_count"] for r in own)
langs = Counter(r["language"] for r in own if r["language"])
contrib = streak = longest = None
try:
    q = '{user(login:"%s"){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount date}}}}}}' % user
    d = call("https://api.github.com/graphql", json.dumps({"query": q}).encode())
    cal = d["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    contrib = cal["totalContributions"]
    days = [x for wk in cal["weeks"] for x in wk["contributionDays"]]
    run = longest = 0
    for x in days:
        run = run + 1 if x["contributionCount"] else 0; longest = max(longest, run)
    streak = 0
    for x in reversed(days):
        if x["contributionCount"]: streak += 1
        elif x is days[-1]: continue
        else: break
except Exception: pass
GOLD, TEXT, MUTED, LINE, BG, PANEL = "#d9b877", "#e8e6e1", "#8a8a96", "#23232f", "#0a0a0f", "#10101a"
SERIF, SANS = "Georgia, serif", "'Segoe UI', Arial, sans-serif"
fmt = lambda v: "–" if v is None else f"{v:,}"
items = [("REPOSITORIES", u["public_repos"]), ("STARS EARNED", stars), ("CONTRIBUTIONS · 1 YR", contrib), ("CURRENT STREAK", None if streak is None else f"{streak}d")]
s = ""
for i, (k, v) in enumerate(items):
    x = 40 + i*235
    s += f'<text x="{x}" y="62" font-family="{SANS}" font-size="11" letter-spacing="3" fill="{GOLD}">{k}</text>'
    s += f'<text x="{x}" y="112" font-family="{SERIF}" font-size="46" fill="{TEXT}">{v if isinstance(v,str) else fmt(v)}</text>'
    if i: s += f'<line x1="{x-24}" y1="44" x2="{x-24}" y2="120" stroke="{LINE}"/>'
pal = ["#d9b877", "#8fb4ff", "#a99bf0", "#8fcfa3", "#e58a7b", "#7cc6e8", "#8a8a96"]
tot = sum(langs.values()) or 1
top = langs.most_common(6)
bar, x, leg = "", 40, ""
for i, (n, c) in enumerate(top):
    wd = 920*c/tot
    bar += f'<rect x="{x:.1f}" y="168" width="{max(wd-3,2):.1f}" height="8" rx="4" fill="{pal[i]}"/>'; x += wd
    lx = 40 + i*155
    leg += f'<circle cx="{lx+4}" cy="204" r="4" fill="{pal[i]}"/><text x="{lx+16}" y="209" font-family="{SANS}" font-size="13" fill="#c9c7c0">{n} <tspan fill="{MUTED}">{100*c/tot:.0f}%</tspan></text>'
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 240" width="1000" height="240">
<rect x="1" y="1" width="998" height="238" rx="16" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>
{s}<text x="40" y="152" font-family="{SANS}" font-size="11" letter-spacing="3" fill="{GOLD}">LANGUAGES · BY REPOSITORY</text>{bar}{leg}</svg>'''
open(out, "w", encoding="utf-8").write(svg); print("ok", dict(top), contrib, streak)
