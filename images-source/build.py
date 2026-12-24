"""Draws the images for the Matangi Labs organization README, in light and dark.

Run:  pip install fonttools && python3 build.py
Text is converted to outlines, because GitHub shows SVG files without web fonts.
"""
import re, base64, sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = Path(__file__).parent
SRC, OUT = HERE / "source", HERE.parent / "profile" / "images"
OUT.mkdir(parents=True, exist_ok=True)

# The same values as app/globals.css of the website
THEMES = {
    "light": dict(bg="#fafafa", card="#ffffff", fg="#171717", second="#525252", muted="#6b6b70",
                  line="#171717", line_o=.12, gold="#a87a06"),
    "dark": dict(bg="#141415", card="#19191b", fg="#ededed", second="#a1a1a6", muted="#8e8e94",
                 line="#ededed", line_o=.13, gold="#e3b341"),
}

class Font:
    def __init__(self, name):
        f = TTFont(SRC / "fonts" / name)
        self.glyphs, self.cmap = f.getGlyphSet(), f.getBestCmap()
        self.upm = f["head"].unitsPerEm
    def width(self, s, size, track=0):
        return sum(self.glyphs[self.cmap[ord(c)]].width * size / self.upm + track * size for c in s) - track * size
    def path(self, s, x, y, size, track=0):
        out, k = [], size / self.upm
        for c in s:
            g = self.glyphs[self.cmap[ord(c)]]
            pen = SVGPathPen(self.glyphs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
            g.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
            out.append(pen.getCommands())
            x += g.width * k + track * size
        return "".join(out)

SANS, MED, MONO = Font("Geist-Regular.ttf"), Font("Geist-Medium.ttf"), Font("GeistMono-Regular.ttf")

def text(font, s, x, y, size, fill, track=0, anchor="start"):
    if anchor == "end": x -= font.width(s, size, track)
    if anchor == "middle": x -= font.width(s, size, track) / 2
    return f'<path fill="{fill}" d="{font.path(s, x, y, size, track)}"/>'

def wrap(font, s, size, width):
    lines = [""]
    for w in s.split():
        t = (lines[-1] + " " + w).strip()
        if font.width(t, size) > width and lines[-1]: lines.append(w)
        else: lines[-1] = t
    return lines

def para(font, s, x, y, size, fill, width, lead):
    ls = wrap(font, s, size, width)
    return "".join(text(font, l, x, y + i * lead, size, fill) for i, l in enumerate(ls)), y + (len(ls) - 1) * lead

def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<title>{title}</title>{body}</svg>')

MARK = re.search(r'<symbol id="mark"[^>]*>(.*)</symbol>', (SRC / "mark.svg").read_text(), re.S).group(1)

def mark(x, y, h, t):
    k = h / 1806
    m = MARK.replace("currentColor", t["fg"]).replace("var(--gold)", t["gold"])
    m = re.sub(r"var\(--gold,[^)]*\)", t["gold"], m)
    return f'<g transform="translate({x} {y}) scale({k:.5f})">{m}</g>'

# ---------- hero ----------
def strings(w, y0, gap, t):
    """Four veena strings. Each one is plucked once when the page loads, then rests."""
    import math
    moving, still = "", ""
    for i in range(4):
        y, sw = y0 + i * gap, 2.5 - i * .5
        at = w * (.30 + .1 * i)
        rest = f"M0 {y}Q{at:.0f} {y} {w} {y}"
        frames, n = [], 72
        for f in range(n + 1):
            s = f / n * 1.2
            a = 0 if f == n else 13 * math.exp(-4 * s) * math.sin(2 * math.pi * (5 + i) * s)
            frames.append(f"M0 {y}Q{at:.0f} {y + a:.1f} {w} {y}")
        attrs = f'fill="none" stroke="{t["gold"]}" stroke-width="{sw}"'
        moving += (f'<path {attrs} d="{rest}"><animate attributeName="d" begin="{.5 + i * .16:.2f}s" dur="1.2s" '
                   f'values="{";".join(frames)}"/></path>')
        still += f'<path {attrs} d="{rest}"/>'
    return ('<style>.s{display:none}@media(prefers-reduced-motion:reduce){.m{display:none}.s{display:inline}}</style>'
            f'<g class="m">{moving}</g><g class="s">{still}</g>')

ALT = "Matangi Labs: open tools that keep developers posted"
def hero(t):
    w, h = 840, 344
    b = "".join(text(MED, l, 0, 84 + i * 62, 60, t["fg"], -.04) for i, l in
                enumerate(["Open tools that", "keep developers", "posted"]))
    return svg(w, h, b + mark(620, 6, 254, t) + strings(w, 288, 14, t), ALT)

def hero_phone(t):
    w, h = 400, 350
    b = "".join(text(MED, l, 0, 178 + i * 44, 42, t["fg"], -.04) for i, l in
                enumerate(["Open tools that", "keep developers", "posted"]))
    return svg(w, h, mark(0, 4, 120, t) + b + strings(w, 304, 11, t), ALT)

# ---------- tiles ----------
def panel(x, y, w, h, t):
    return (f'<rect x="{x + .5}" y="{y + .5}" width="{w - 1}" height="{h - 1}" fill="{t["bg"]}" '
            f'stroke="{t["line"]}" stroke-opacity="{t["line_o"]}"/>')

def data_uri(p):
    kind = {"svg": "svg+xml", "webp": "webp", "png": "png"}[p.suffix[1:]]
    return f"data:image/{kind};base64,{base64.b64encode(p.read_bytes()).decode()}"

def app(name, tagline, crop, theme, box, phone=False):
    """A big tile: icon, name, one line, and a real screenshot that runs off the corner."""
    t = THEMES[theme]
    W, H, x, w, h = box
    p, s = (22, 1.1) if phone else (24, 1)
    b = panel(x, 0, w, h, t)
    b += f'<image x="{x + p}" y="{p}" width="{40 * s}" height="{40 * s}" href="{data_uri(SRC / (name + "-icon.svg"))}"/>'
    if name == "statuswire" and theme == "dark":  # The icon is as dark as the tile, so it needs an edge
        b += f'<rect x="{x + p + .5}" y="{p + .5}" width="{40 * s - 1}" height="{40 * s - 1}" rx="{9 * s}" fill="none" stroke="{t["line"]}" stroke-opacity=".2"/>'
    b += text(MED, name, x + p + 40 * s + 13, p + 18 * s, 21 * s, t["fg"], -.02)
    b += text(SANS, tagline, x + p + 40 * s + 13, p + 38 * s, 14.5, t["second"])
    sx, sy, k = crop
    ix, iy = x + p, p + 40 * s + 22
    iw, ih = x + w - 1 - ix, h - 1 - iy
    b += (f'<svg x="{ix}" y="{iy}" width="{iw}" height="{ih}" viewBox="{sx} {sy} {iw / k:.2f} {ih / k:.2f}">'
          f'<image width="1600" height="1000" href="{data_uri(SRC / f"{name}-{theme}.webp")}"/></svg>')
    b += f'<path d="M{ix + .5} {h - 1}V{iy + .5}H{x + w - 1}" fill="none" stroke="{t["line"]}" stroke-opacity="{t["line_o"]}"/>'
    return svg(W, H, b, f"{name}: {tagline}")

def small(title, body, art, theme, box, phone=False):
    t = THEMES[theme]
    W, H, x, w, h = box
    p, s = (22, 1.2) if phone else (20, 1)
    b = panel(x, 0, w, h, t) + art(t, x + p, p, w - 2 * p, s, h > 300)
    ls = wrap(SANS, body, 13.5 * s, w - 2 * p)
    y = h - p - 3 - (len(ls) - 1) * 19 * s
    b += "".join(text(SANS, l, x + p, y + i * 19 * s, 13.5 * s, t["second"]) for i, l in enumerate(ls))
    b += text(MED, title, x + p, y - 22 * s, (16 if h > 300 and not phone else 17 * s), t["fg"], -.015)
    return svg(W, H, b, title)

def fan(ends, hub, t, x, y, w, s, into, step):
    """Several lines that join into one string, or one string that splits into several."""
    fs = 13 * s
    mid = y + step * (len(ends) - 1) / 2 + 9 * s
    hub_w = MONO.width(hub, fs) if into else MED.width(hub, 14 * s, -.01)
    end_w = max(SANS.width(e, fs) for e in ends)
    b = ""
    if into:
        a, z = x + end_w + 10 * s, x + w - hub_w - 10 * s
        b += text(MONO, hub, x + w, mid + 4 * s, fs, t["gold"], anchor="end")
    else:
        a, z = x + w - end_w - 10 * s, x + hub_w + 10 * s
        b += text(MED, hub, x, mid + 5 * s, 14 * s, t["fg"], -.01)
    m = a + (z - a) * .62
    for i, e in enumerate(ends):
        ly = y + i * step + 9 * s
        b += text(SANS, e, x if into else x + w - end_w, ly + 4 * s, fs, t["second"])
        b += f'<path fill="none" stroke="{t["muted"]}" stroke-width="1" d="M{a:.1f} {ly:.1f}C{(a + m) / 2:.1f} {ly:.1f} {(a + m) / 2:.1f} {mid:.1f} {m:.1f} {mid:.1f}"/>'
    b += f'<path stroke="{t["gold"]}" stroke-width="2" d="M{m:.1f} {mid:.1f}H{z:.1f}"/>'
    return b

# On a computer these tiles are tall and show the whole list. On a phone they show the first lines.
VENDORS = ["GitHub", "OpenAI", "Claude", "Cloudflare", "Stripe", "Slack", "Vercel", "npm"]
REPOS = ["AFFiNE", "AppFlowy", "SiYuan", "Logseq", "Outline"]
def feeds(t, x, y, w, s, tall): return fan(VENDORS if tall else VENDORS[:4], "current.json", t, x, y, w, s, True, 31 if tall else 23 * s)
def alts(t, x, y, w, s, tall): return fan(REPOS if tall else REPOS[:4], "Notion", t, x, y, w, s, False, 50 if tall else 23 * s)

def ask(t, x, y, w, s, tall):
    q, fs = "Is it us, or is OpenAI down?", 13.5 * s
    bw = MED.width(q, fs) + 24 * s
    return (f'<rect x="{x + .5}" y="{y + 8 * s}" width="{bw:.1f}" height="{36 * s}" fill="{t["card"]}" stroke="{t["line"]}" stroke-opacity="{t["line_o"] * 1.6}"/>'
            + text(MED, q, x + 12 * s, y + 31 * s, fs, t["fg"]))

def ci(t, x, y, w, s, tall):
    fs, b = 13 * s, ""
    for i, (k, v) in enumerate([("services:", "stripe"), ("", "github"), ("", "npm")]):
        b += text(MONO, k, x, y + (14 + i * 20) * s, fs, t["muted"]) if k else ""
        b += text(MONO, v, x + MONO.width("services: ", fs), y + (14 + i * 20) * s, fs, t["gold"])
    return b

STATUS = ("statuswire", "Every vendor you depend on, on one screen")
STAR = ("starwire", "Open source repos worth a look")
SMALL = {
    "feeds": ("Many status pages, one feed", "The state of more than 900 services as open data, with no key", feeds),
    "ask": ("Ask your AI assistant", "An MCP server gives it the same live status data", ask),
    "alternatives": ("One paid tool, many open ones", "Pick a product you pay for and see what can replace it", alts),
    "ci": ("Check vendors in CI", "A red build tells you if a service it needs had an incident", ci),
}
# Canvas width and height, then the panel inside it. The empty edge is the gap between tiles.
BIG_L, BIG_R = (560, 412, 0, 554, 400), (560, 412, 6, 554, 400)
BOX = {"feeds": (280, 412, 6, 274, 400), "alternatives": (280, 412, 0, 274, 400),
       "ask": (420, 192, 0, 414, 180), "ci": (420, 192, 6, 414, 180)}
PHONE_BIG, PHONE_SM = (400, 402, 0, 400, 390), (400, 242, 0, 400, 230)

for theme, t in THEMES.items():
    files = {
        "hero": hero(t), "hero-phone": hero_phone(t),
        "statuswire": app(*STATUS, (56, 62, .56), theme, BIG_L),
        "starwire": app(*STAR, (290, 68, .56), theme, BIG_R),
        "statuswire-phone": app(*STATUS, (56, 62, .56), theme, PHONE_BIG, True),
        "starwire-phone": app(*STAR, (290, 68, .56), theme, PHONE_BIG, True),
    }
    for key, (title, body, art) in SMALL.items():
        files[key] = small(title, body, art, theme, BOX[key])
        files[key + "-phone"] = small(title, body, art, theme, PHONE_SM, True)
    for name, s in files.items():
        (OUT / f"{name}-{theme}.svg").write_text(s)
