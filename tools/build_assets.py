"""Draws the profile images: assets/hero-*.svg and assets/brief-*.svg.

Text is converted to outlines, so edit the copy here and rebuild:

    uv run --with fonttools --with uharfbuzz --with pillow tools/build_assets.py

Fonts (Newsreader and DM Mono, both OFL) are downloaded once into ~/.cache.
"""
import base64, io, pathlib, urllib.request
import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
CACHE = pathlib.Path.home() / ".cache" / "profile-fonts"
OFL = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
FONTS = {
    "serif": ("newsreader/Newsreader%5Bopsz,wght%5D.ttf", {"opsz": 72, "wght": 380}),
    "italic": ("newsreader/Newsreader-Italic%5Bopsz,wght%5D.ttf", {"opsz": 72, "wght": 380}),
    "mono": ("dmmono/DMMono-Regular.ttf", None),
    "monom": ("dmmono/DMMono-Medium.ttf", None),
}

INK, PAPER, WARM = "#12130f", "#f5f5f5", "#e4dfdb"
THEMES = {
    "light": dict(bg=PAPER, line="#d5d5d5", text="#131313", soft="#55554f", dots="#cfcdc8",
                  tag=INK, tag_text=PAPER, tag_shadow="#a9a69f", panel=WARM, sage="#53625f",
                  top="#ffffff", top_line="#d5d5d5"),
    "dark": dict(bg=INK, line="#34352f", text=PAPER, soft="#b4b2ab", dots="#33342e",
                 tag=PAPER, tag_text="#131313", tag_shadow="#6b6a64", panel="#d3cfc9", sage="#a9c2bb",
                 top="#24251f", top_line="#3d3e37"),
}


class Font:
    def __init__(self, key):
        path, axes = FONTS[key]
        CACHE.mkdir(parents=True, exist_ok=True)
        raw, ready = CACHE / path.split("/")[-1], CACHE / f"{key}.ttf"
        if not ready.exists():
            urllib.request.urlretrieve(OFL + path, raw)
            tt = TTFont(raw)
            (instantiateVariableFont(tt, axes) if axes else tt).save(ready)
        self.key, self.tt = key, TTFont(ready)
        self.glyphs, self.order = self.tt.getGlyphSet(), self.tt.getGlyphOrder()
        self.upem, self.cmap = self.tt["head"].unitsPerEm, self.tt.getBestCmap()
        self.hb = hb.Font(hb.Face(hb.Blob.from_file_path(str(ready))))

    def shape(self, s):
        missing = [c for c in s if ord(c) not in self.cmap]
        assert not missing, f"{self.key} has no glyph for {missing}"
        buf = hb.Buffer(); buf.add_str(s); buf.guess_segment_properties()
        hb.shape(self.hb, buf, {"kern": True, "liga": self.key in ("serif", "italic")})
        return [(self.order[i.codepoint], p.x_advance, p.x_offset) for i, p in zip(buf.glyph_infos, buf.glyph_positions)]


F = {k: Font(k) for k in FONTS}


class Canvas:
    def __init__(self, w, h, title, desc):
        self.w, self.h, self.title, self.desc, self.defs, self.body, self.css = w, h, title, desc, {}, [], []

    def add(self, *s): self.body += s

    def rect(self, x, y, w, h, fill="none", stroke=None, r=0, extra=""):
        s = f' stroke="{stroke}"' if stroke else ""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{s} {extra}/>')

    def line(self, d, stroke, w=1, extra=""):
        self.add(f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{w}" {extra}/>')

    @staticmethod
    def measure(s, font, size, ls=0):
        g = F[font].shape(s)
        return sum(a for _, a, _ in g) * size / F[font].upem + ls * (len(g) - 1)

    def text(self, x, y, s, font, size, fill, ls=0, anchor="start", fit=None):
        width = self.measure(s, font, size, ls)
        assert fit is None or width <= fit, f"{s!r} is {width:.0f}px wide, only {fit}px free"
        x -= {"start": 0, "middle": width / 2, "end": width}[anchor]
        f, k = F[font], size / F[font].upem
        out, pen_x = [], x
        for name, adv, off in f.shape(s):
            gid = f"{font[0]}{font[-1]}{f.order.index(name)}"
            if gid not in self.defs:
                pen = SVGPathPen(f.glyphs, ntos=lambda v: f"{v:.0f}")
                f.glyphs[name].draw(TransformPen(pen, (1000 / f.upem, 0, 0, -1000 / f.upem, 0, 0)))
                self.defs[gid] = pen.getCommands()
            if self.defs[gid]:
                gx = (pen_x + off * k - x) * 1000 / size
                out.append(f'<use href="#{gid}" x="{gx:.0f}"/>')
            pen_x += adv * k + ls
        self.add(f'<g fill="{fill}" transform="translate({x:.2f} {y}) scale({size / 1000})">{"".join(out)}</g>')
        return width

    def tag(self, x, y, s, t, size=12):
        w = self.measure(s, "monom", size, .8) + 24 + size * 1.5
        self.rect(x + 4, y + 4, round(w, 1), 32, t["tag_shadow"])
        self.rect(x, y, round(w, 1), 32, t["tag"])
        self.text(x + 12, y + 20.5, s, "monom", size, t["tag_text"], .8)
        a = size * .6
        self.line(f"M{x + w - 12 - a:.1f} {y + 16 - a / 2:.1f}l{a:.1f} {a:.1f}m0 {-a * .75:.1f}v{a * .75:.1f}h{-a * .75:.1f}", t["tag_text"], 1.5)

    def save(self, name):
        defs = "".join(f'<path id="{i}" d="{d}"/>' for i, d in self.defs.items() if d)
        css = "".join(self.css) + "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
               f'role="img" aria-labelledby="t d"><title id="t">{self.title}</title><desc id="d">{self.desc}</desc>'
               f'<style>{css}</style><defs>{defs}</defs>{"".join(self.body)}</svg>')
        (ROOT / "assets" / name).write_text(svg)
        print(f"{name:28}{len(svg) / 1024:6.0f} KB")


def portrait():
    im = Image.open(ROOT / "tools" / "portrait.png").convert("RGBA")
    grey = im.convert("L")
    out = Image.merge("LA", (grey, im.getchannel("A"))).resize((480, 480), Image.LANCZOS)
    buf = io.BytesIO(); out.save(buf, "WEBP", quality=88, method=6)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()


PORTRAIT = portrait()


def dots(c, t, x, y, w, h):
    c.add(f'<pattern id="p" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="{t["dots"]}"/></pattern>')
    c.rect(x, y, w, h, "url(#p)")


def framed_portrait(c, t, x, y, w, h):
    side = max(w + 12, h - 12)
    c.rect(x + 7, y + 7, w, h, t["tag_shadow"])
    c.rect(x, y, w, h, t["panel"])
    c.add(f'<clipPath id="c"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'
          f'<image href="{PORTRAIT}" x="{x + (w - side) / 2}" y="{y + 12}" width="{side}" height="{side}" clip-path="url(#c)"/>')


def headline(c, t, x, y, size, lead):
    c.text(x, y, "The one who", "serif", size, t["text"], -size * .012)
    c.text(x, y + lead, "helps make it", "serif", size, t["text"], -size * .012)
    w = c.text(x, y + 2 * lead, "all work.", "italic", size, t["text"], -size * .012)
    uy = y + 2 * lead + size * .19
    c.css.append(f".u{{stroke-dasharray:{w:.0f};animation:u 1.1s .3s ease-out backwards}}@keyframes u{{from{{stroke-dashoffset:{w:.0f}}}}}")
    c.line(f"M{x} {uy:.1f}h{w:.0f}", t["sage"], 2, 'class="u"')


HERO = ("Minh Hiep Le, Full Stack Software Engineer on klarva by KLAR.ai",
        "Headline: The one who helps make it all work. Black and white portrait of Hiep, labelled: an actual person.")


def hero(theme):
    t = THEMES[theme]
    c = Canvas(840, 404, *HERO)
    c.rect(.5, .5, 839, 403, t["bg"], t["line"], 10)
    dots(c, t, 468, 20, 354, 366)
    c.text(44, 62, "MINH HIEP LE", "monom", 13, t["text"], 1.3)
    headline(c, t, 42, 142, 70, 68)
    c.text(44, 334, "Full Stack Software Engineer", "mono", 15, t["text"], fit=440)
    c.text(44, 358, "klarva by KLAR.ai", "mono", 15, t["soft"], fit=440)
    framed_portrait(c, t, 530, 66, 256, 290)
    c.tag(494, 46, "AN ACTUAL PERSON", t)
    c.save(f"hero-{theme}.svg")

    c = Canvas(400, 624, *HERO)
    c.rect(.5, .5, 399, 623, t["bg"], t["line"], 10)
    dots(c, t, 18, 336, 366, 270)
    c.text(28, 50, "MINH HIEP LE", "monom", 14, t["text"], 1.3)
    headline(c, t, 26, 116, 60, 58)
    c.text(28, 284, "Full Stack Software Engineer", "mono", 16, t["text"], fit=350)
    c.text(28, 308, "klarva by KLAR.ai", "mono", 16, t["soft"], fit=350)
    framed_portrait(c, t, 72, 354, 256, 240)
    c.tag(40, 338, "AN ACTUAL PERSON", t, 13)
    c.save(f"hero-{theme}-mobile.svg")


SEEN = [("Your brand", ["Tell klarva who", "you are."]),
        ("Look around", ["It researches", "TikTok for you."]),
        ("Get briefs", ["Concept, hook,", "script, shot list."]),
        ("Your call", ["Schedule, tweak,", "or say why not."])]
BUILT = [("Sign-up and API", ["Cognito", "API Gateway", "Python on Lambda"]),
         ("Research jobs", ["EventBridge", "Step Functions", "ECS Fargate"]),
         ("AI services", ["Several LLMs", "Strict schemas", "Prompt evals"]),
         ("Web app", ["React, TypeScript", "Content calendar", "Workshop"])]
MEMORY = "A discarded brief and its reason feed the next one"
BASE = "Terraform  /  CI/CD  /  tests  /  monitoring  /  Stripe billing"
BRIEF = ("How a klarva brief gets made, and the part Hiep works on",
         "Above the line, what a social team sees: 1 your brand, 2 look around, 3 get briefs, 4 your call. "
         "Below the line, what Hiep works on: sign-up and API, research jobs, AI services and the web app. "
         "Discarded briefs feed back into the AI services. Terraform, CI/CD, tests, monitoring and Stripe billing sit under everything.")
UNDER = dict(line="#3d3e37", card="#1d1e19", text=PAPER, soft="#b4b2ab", sage="#a9c2bb")


def pulse(c, d, length, secs, delay=0):
    """A short bright dash that travels along the path d."""
    n = len(c.css)
    c.css.append(f".f{n}{{stroke-dasharray:14 {length};animation:f{n} {secs}s {delay}s linear infinite}}"
                 f"@keyframes f{n}{{from{{stroke-dashoffset:14}}to{{stroke-dashoffset:-{length}}}}}")
    c.line(d, PAPER, 2, f'class="f{n}" stroke-linecap="round"')


def brief(theme):
    t, u = THEMES[theme], UNDER
    c = Canvas(840, 560, *BRIEF)
    c.add('<clipPath id="r"><rect width="840" height="560" rx="10"/></clipPath><g clip-path="url(#r)">')
    c.rect(0, 0, 840, 214, t["top"])
    c.rect(0, 214, 840, 346, INK)
    c.add("</g>")
    c.text(32, 40, "WHAT A SOCIAL TEAM SEES", "monom", 12, t["soft"], 1.1)
    xs = [32 + i * 198 for i in range(4)]
    for i, (x, (head, body)) in enumerate(zip(xs, SEEN)):
        c.text(x, 92, str(i + 1), "italic", 30, t["sage"])
        c.text(x + 22, 92, head, "serif", 25.5, t["text"], fit=150)
        for j, row in enumerate(body):
            c.text(x, 122 + j * 20, row, "mono", 13.5, t["soft"], fit=180)
        c.line(f"M{x + 8} 168V276", t["sage"] if theme == "dark" else "#8d9a96", 1.5)
        c.add(f'<circle cx="{x + 8}" cy="168" r="4" fill="{t["sage"]}"/>')
    c.tag(449, 198, "I WORK DOWN HERE", t if theme == "dark" else THEMES["dark"])
    for i, (x, (head, body)) in enumerate(zip(xs, BUILT)):
        c.rect(x, 276, 182, 124, u["card"], u["line"], 4)
        c.text(x + 14, 303, head, "monom", 14, u["text"], fit=158)
        for j, row in enumerate(body):
            c.text(x + 14, 329 + j * 20, row, "mono", 13, u["soft"], fit=158)
        if i < 3:
            c.line(f"M{x + 182} 338h16", u["sage"], 1.5)
    loop = f"M{xs[3] + 91} 400V434H{xs[2] + 91}V408"
    c.line(loop, u["sage"], 1.5)
    c.line(f"M{xs[2] + 86} 414l5 -7l5 7", u["sage"], 1.5)
    pulse(c, loop, 260, 3.6)
    c.text(xs[2] + 78, 438, MEMORY, "mono", 13, u["sage"], anchor="end", fit=460)
    c.rect(32, 476, 776, 48, u["card"], u["line"], 4)
    c.text(420, 505, BASE, "mono", 14, u["text"], anchor="middle", fit=740)
    c.rect(.5, .5, 839, 559, "none", t["top_line"], 10)
    c.save(f"brief-{theme}.svg")

    c = Canvas(400, 1010, *BRIEF)
    c.add('<clipPath id="r"><rect width="400" height="1010" rx="10"/></clipPath><g clip-path="url(#r)">')
    c.rect(0, 0, 400, 396, t["top"])
    c.rect(0, 396, 400, 614, INK)
    c.add("</g>")
    c.text(28, 44, "WHAT A SOCIAL TEAM SEES", "monom", 14, t["soft"], 1.1)
    for i, (head, body) in enumerate(SEEN):
        y = 92 + i * 76
        c.text(28, y, str(i + 1), "italic", 32, t["sage"])
        c.text(56, y, head, "serif", 29, t["text"])
        c.text(56, y + 24, " ".join(body), "mono", 15, t["soft"], fit=320)
    c.tag(150, 380, "I WORK DOWN HERE", t if theme == "dark" else THEMES["dark"], 14)
    for i, (head, body) in enumerate(BUILT):
        y = 444 + i * 104
        c.rect(28, y, 320, 88, u["card"], u["line"], 4)
        c.text(44, y + 32, str(i + 1), "italic", 26, u["sage"])
        c.text(68, y + 31, head, "monom", 16, u["text"])
        cut = 1 if i == 3 else 2
        body = [b[0].lower() + b[1:] if b in ("Strict schemas", "Prompt evals", "Content calendar") else b for b in body]
        c.text(44, y + 54, ", ".join(body[:cut]) + ",", "mono", 14.5, u["soft"], fit=296)
        c.text(44, y + 74, ", ".join(body[cut:]), "mono", 14.5, u["soft"], fit=296)
        if i < 3:
            c.line(f"M188 {y + 88}v16", u["sage"], 1.5)
    loop = "M348 800H374V696H356"
    c.line(loop, u["sage"], 1.5)
    c.line("M362 691l-7 5l7 5", u["sage"], 1.5)
    pulse(c, loop, 150, 3)
    c.text(28, 878, "A discarded brief and its reason", "mono", 15, u["sage"], fit=344)
    c.text(28, 898, "feed the next one", "mono", 15, u["sage"], fit=344)
    c.rect(28, 920, 344, 66, u["card"], u["line"], 4)
    c.text(200, 948, "Terraform  /  CI/CD  /  tests", "mono", 14.5, u["text"], anchor="middle", fit=320)
    c.text(200, 970, "monitoring  /  Stripe billing", "mono", 14.5, u["text"], anchor="middle", fit=320)
    c.rect(.5, .5, 399, 1009, "none", t["top_line"], 10)
    c.save(f"brief-{theme}-mobile.svg")


for name in THEMES:
    hero(name)
    brief(name)
