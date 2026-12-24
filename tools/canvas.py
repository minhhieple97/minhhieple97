"""Fonts, colours and a small SVG canvas that turns text into outlines."""
import pathlib, urllib.request
import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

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
                  tag=INK, tag_text=PAPER, tag_shadow="#a9a69f", sage="#53625f",
                  top="#ffffff", top_line="#d5d5d5"),
    "dark": dict(bg=INK, line="#34352f", text=PAPER, soft="#b4b2ab", dots="#33342e",
                 tag=PAPER, tag_text="#131313", tag_shadow="#6b6a64", sage="#a9c2bb",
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

    def anim(self, frames, secs, ease="linear", rest=""):
        """Adds looping keyframes, given as (seconds, css) pairs, and returns the class name."""
        n = f"a{len(self.css)}"
        keys = "".join(f"{100 * at / secs:.2f}%{{{css}}}" for at, css in frames)
        self.css.append(f".{n}{{{rest}animation:{n} {secs}s {ease} infinite}}@keyframes {n}{{{keys}}}")
        return n

    def show(self, start, end, secs, off="opacity:0", on="opacity:1", fade=.3, rest=""):
        """Switches from the off style to the on style between start and end."""
        return self.anim([(0, off), (start, off), (start + fade, on), (end, on), (min(end + fade, secs), off), (secs, off)],
                         secs, "ease-in-out", rest)

    def pulse(self, d, length, start, travel, secs, color=PAPER, w=2.5):
        """Sends one bright dash along the path d."""
        off, out = "stroke-dashoffset:16", f"stroke-dashoffset:-{length}"
        n = self.anim([(0, off), (start, off), (start + travel, out), (secs, out)], secs)
        self.line(d, color, w, f'class="{n}" stroke-dasharray="16 {length + 20}" stroke-dashoffset="16"')

    def group(self, x=0, y=0, cls=""):
        self.add(f'<g transform="translate({x} {y})"' + (f' class="{cls}"' if cls else "") + ">")

    def end(self): self.add("</g>")

    def save(self, name):
        defs = "".join(f'<path id="{i}" d="{d}"/>' for i, d in self.defs.items() if d)
        css = "".join(self.css) + "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
               f'role="img" aria-labelledby="t d"><title id="t">{self.title}</title><desc id="d">{self.desc}</desc>'
               f'<style>{css}</style><defs>{defs}</defs>{"".join(self.body)}</svg>')
        (ROOT / "assets" / name).write_text(svg)
        print(f"{name:28}{len(svg) / 1024:6.0f} KB")
