"""Draw the profile header from live GitHub data. Standard library only.

Usage: GITHUB_TOKEN=... python scripts/build_header.py
Writes assets/header-dark.svg and assets/header-light.svg.
"""
import json
import os
import re
import urllib.request
from datetime import date
from html import escape
from pathlib import Path

USER, REPO = "Adityasah2004", "NotchNux"
QUERY = """query($u:String!,$r:String!){
  user(login:$u){contributionsCollection{contributionCalendar{
    totalContributions weeks{contributionDays{date contributionCount}}}}
    repositories(first:100,privacy:PUBLIC,isFork:false,ownerAffiliations:OWNER){nodes{name
      languages(first:20,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}}
  repository(owner:$u,name:$r){stargazerCount forkCount}}"""
THEMES = {
    "dark": dict(bg="#0b0e14", bar="#121722", line="#232b3a", text="#d7deea", dim="#7d8aa0",
                 key="#7aa2ff", wave="#7aa2ff", hot="#ff8f6b", pill="#000000", pilltext="#e8edf6"),
    "light": dict(bg="#fbfcfe", bar="#eef1f6", line="#d3dae5", text="#1b2330", dim="#5b677a",
                  key="#2f5fd0", wave="#3f6fe0", hot="#d4512a", pill="#11151d", pilltext="#e8edf6"),
}
W, H, PAD = 760, 660, 32
LANGS = 5
# These would skew the count: notebooks store their output, HTML and CSS are
# markup, and POC is mostly a copied library.
SKIP_LANGS, SKIP_REPOS = {"Jupyter Notebook", "HTML", "CSS"}, {"POC"}
COLS, CELL_W, CELL_H = 29, 6, 11
PHONE = r"""

       .
%@@@@@@@@#.
@@@@@@@@@@*
@@@@@@@@@%.
@@@@+::..
#@@@%
.@@@@#
 -@@@@#.          :==.
  :@@@@@=        #@@@@+
   .#@@@@%=.    .@@@@@%
     -%@@@@@#+: :@@@@@%
       -#@@@@@@@@@@@@@#
          -*%@@@@@@@@@*
              :=+*@@@#.
"""[1:-1].split("\n")
WAVES = r"""
               .:
               *%@@*-
                  :=%@+
              -#+-   =@%.
               -+%@+  .@@
                  =@*  -@+
                   *@   +-








"""[1:-1].split("\n")
MONO = "ui-monospace,SFMono-Regular,'JetBrains Mono',Menlo,Consolas,'DejaVu Sans Mono',monospace"


def fetch():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"u": USER, "r": REPO}}).encode(),
        headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "profile-header"})
    with urllib.request.urlopen(req, timeout=30) as res:
        body = json.load(res)
    if body.get("errors"):
        raise SystemExit(body["errors"])
    return body["data"]


def languages(repos):
    """Share of code size per language, largest first."""
    sizes = {}
    for repo in repos:
        if repo["name"] in SKIP_REPOS:
            continue
        for e in repo["languages"]["edges"]:
            if e["node"]["name"] not in SKIP_LANGS:
                sizes[e["node"]["name"]] = sizes.get(e["node"]["name"], 0) + e["size"]
    total = sum(sizes.values()) or 1
    return [(n, s / total) for n, s in sorted(sizes.items(), key=lambda x: -x[1])[:LANGS]]


def ascii_art(lines, cls, colour):
    """One <text> per run of characters, stretched to the grid so any font lines up."""
    out = []
    for row, line in enumerate(lines):
        for m in re.finditer(r"\S+", line):
            out.append(f'<text x="{PAD+m.start()*CELL_W}" y="{108+row*CELL_H}" textLength="{len(m[0])*CELL_W}" lengthAdjust="spacingAndGlyphs">{escape(m[0])}</text>')
    return f'<g class="a {cls}" fill="{colour}" aria-hidden="true">' + "".join(out) + "</g>"


def draw(data, c):
    cal = data["user"]["contributionsCollection"]["contributionCalendar"]
    repo = data["repository"]
    weeks = [(date.fromisoformat(w["contributionDays"][0]["date"]),
              sum(d["contributionCount"] for d in w["contributionDays"])) for w in cal["weeks"]]
    total = f"{cal['totalContributions']:,}"
    rows = [
        ("work", "Co-founder and CEO, Resonera.ai"),
        ("build", "AI agents that make and answer phone calls"),
        ("calls in", "Hindi, Tamil, Marathi and more"),
        ("desktop", "GNOME on Fedora"),
        ("notchnux", f"{repo['stargazerCount']} stars, {repo['forkCount']} forks"),
    ]
    langs = languages(data["user"]["repositories"]["nodes"])
    spoken = ", ".join(f"{n} {s:.0%}" for n, s in langs)
    o = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
<title id="t">Aditya, co-founder and CEO of Resonera.ai</title>
<desc id="d">A terminal window. {escape(". ".join(f"{k}: {v}" for k, v in rows))}. Code by language: {escape(spoken)}. Below it, {total} contributions from the past year drawn as an audio waveform, one bar per week.</desc>
<style>
text{{font-family:{MONO};font-size:16px;fill:{c["text"]}}}
.k{{fill:{c["key"]}}} .d{{fill:{c["dim"]}}} .s{{font-size:13px}}
.a text{{font-size:10px;font-weight:700;fill:inherit}} .r{{animation:ring 2.4s ease-in-out infinite}}
.g{{transform-box:fill-box;transform-origin:left;animation:fill .9s cubic-bezier(.2,.8,.2,1) backwards}}
.b{{transform-box:fill-box;transform-origin:center;animation:grow .6s cubic-bezier(.2,.8,.2,1) backwards}}
.e{{transform-box:fill-box;transform-origin:center;animation:eq 1.1s ease-in-out infinite alternate}}
.p{{animation:play 14s linear infinite}}
.c{{animation:blink 1.1s steps(1) infinite}}
@keyframes ring{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}
@keyframes fill{{from{{transform:scaleX(0)}}}}
@keyframes grow{{from{{transform:scaleY(.2)}}}}
@keyframes eq{{from{{transform:scaleY(.35)}}to{{transform:scaleY(1)}}}}
@keyframes play{{from{{transform:translateX(0)}}to{{transform:translateX({W-2*PAD}px)}}}}
@keyframes blink{{50%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.b,.e,.p,.c,.r,.g{{animation:none}}}}
</style>
<clipPath id="w"><rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12"/></clipPath>
<g clip-path="url(#w)"><rect width="{W}" height="{H}" fill="{c["bg"]}"/>
<rect width="{W}" height="40" fill="{c["bar"]}"/><path d="M0 40.5H{W}" stroke="{c["line"]}"/>''']
    # The notch pill
    pw, px = 268, (W - 268) / 2
    o.append(f'<path d="M{px} 0h{pw}v18a16 16 0 0 1-16 16h-{pw-32}a16 16 0 0 1-16-16z" fill="{c["pill"]}"/>')
    for i, h in enumerate((8, 15, 11, 17, 9)):
        o.append(f'<rect class="e" style="animation-delay:-{i*.27:.2f}s" x="{px+20+i*5}" y="{17-h/2}" width="3" height="{h}" rx="1.5" fill="{c["hot"]}"/>')
    o.append(f'<text class="s" x="{px+58}" y="21.5" style="fill:{c["pilltext"]}">{total} contributions</text>')
    # Terminal
    o.append(f'<text x="{PAD}" y="80"><tspan class="k">aditya@github</tspan><tspan class="d"> ~ $ </tspan>whoami --verbose</text>')
    o.append(ascii_art(PHONE, "", c["key"]))
    o.append(ascii_art(WAVES, "r", c["hot"]))
    left = PAD + COLS * CELL_W + 16
    for i, (k, v) in enumerate(rows):
        o.append(f'<g><text class="k" x="{left}" y="{134+i*28}">{k}</text><text x="{left+94}" y="{134+i*28}">{escape(v)}</text></g>')
    # Languages
    o.append(f'<text x="{PAD}" y="306"><tspan class="k">aditya@github</tspan><tspan class="d"> ~ $ </tspan>github-linguist</text>')
    bar_x, bar_w = PAD + 116, W - 2 * PAD - 116 - 60
    for i, (name, share) in enumerate(langs):
        y = 338 + i * 24
        o.append(f'<text class="k" x="{PAD}" y="{y}">{escape(name)}</text><rect x="{bar_x}" y="{y-10}" width="{bar_w}" height="8" rx="4" fill="{c["bar"]}"/>'
                 f'<rect class="g" style="animation-delay:{i*.08:.2f}s" x="{bar_x}" y="{y-10}" width="{max(8, bar_w*share):.1f}" height="8" rx="4" fill="{c["wave"]}"/>'
                 f'<text x="{W-PAD}" y="{y}" text-anchor="end">{share:.0%}</text>')
    o.append(f'<text x="{PAD}" y="476"><tspan class="k">aditya@github</tspan><tspan class="d"> ~ $ </tspan>play commits.wav<tspan class="c k"> ▌</tspan></text>')
    # Contributions as audio
    mid, amp, step = 554, 56, (W - 2 * PAD) / len(weeks)
    peak = max(n for _, n in weeks) or 1
    o.append(f'<path d="M{PAD} {mid}.5H{W-PAD}" stroke="{c["line"]}"/>')
    last, last_x = None, -99
    for i, (d, n) in enumerate(weeks):
        x, h = PAD + i * step, max(3, 2 * amp * (n / peak) ** .6)
        o.append(f'<rect class="b" style="animation-delay:{i*.012:.2f}s" x="{x+step*.2:.1f}" y="{mid-h/2:.1f}" width="{step*.6:.1f}" height="{h:.1f}" rx="{min(step*.3,h/2):.1f}" fill="{c["hot"] if n == peak else c["wave"]}"><title>Week of {d}: {n}</title></rect>')
        if d.month != last:
            if x - last_x > 44 and x < W - PAD - 24:
                o.append(f'<text class="d s" x="{x:.1f}" y="634">{d:%b}</text>')
                last_x = x
            last = d.month
    o.append(f'<path class="p" d="M{PAD} {mid-amp-8}V{mid+amp+8}" stroke="{c["hot"]}" stroke-width="1.5" opacity=".8"/>')
    o.append(f'</g><rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="none" stroke="{c["line"]}"/></svg>')
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "assets"
    out.mkdir(exist_ok=True)
    data = fetch()
    for name, colours in THEMES.items():
        (out / f"header-{name}.svg").write_text(draw(data, colours), encoding="utf-8")
