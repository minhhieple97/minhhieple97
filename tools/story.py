"""The "Long story, short." picture as an SVG, for browsers that play a long AVIF badly and for visitors who prefer less motion.

tools/media/story holds a picture of this page, sharper pictures of the lines that get read, and frames of the short.
"""
import json

from canvas import INK, PAPER, THEMES, WARM, Canvas
from shorts import MEDIA, U, picture

S = json.loads((MEDIA / "story" / "story.json").read_text())
SECS = 34.5
SAGE, SHADOW, LINE, DOTS = U["sage"], THEMES["dark"]["tag_shadow"], THEMES["dark"]["line"], THEMES["dark"]["dots"]
STORY = ("Long story, short: Anything To Short turns this page into a video",
         "On the left, this README scrolls by while a marker picks out the lines being read. "
         "On the right, a phone plays the short made from it, with captions.")
# When the marker crosses each line, and where the camera goes: it leaves at the first second and is there at the second one.
READ = dict(engineer=(3.17, 5.35), screen=(5.83, 7.2), servers=(8.1, 8.85), payroll=(9.8, 11.75), costs=(12.4, 14.15), wont=(16.5, 17.95),
            purpose=(18.43, 19), own=(19.6, 20.15), built=(20.33, 21.6), voice=(23.77, 25), word=(25.7, 27.6), cut=(28.23, 28.4),
            picture=(29.2, 29.37), sound=(30.17, 30.34))
TRIPS = [(.2, 1.8, "bottom"), (2.55, 3.1, ["engineer"]), (5.42, 5.85, ["screen", "servers"]), (9, 9.55, ["payroll"]), (11.85, 12.15, ["costs"]),
         (14.5, 15.15, ["wont", "purpose"]), (19.15, 19.7, ["own", "built"]), (21.95, 22.5, "whole"), (23.3, 23.75, ["voice"]),
         (25.1, 25.5, ["cut", "word"]), (31, 32.7, "top")]
REST = 21.6  # the moment it rests on: "On my own time, I built one that does."


def view(to, w, h, zoom):
    """The page position in the middle of the window, and the scale."""
    fit = w / S["width"]
    if to in ("top", "bottom", "whole"):
        x, y, s = S["width"] / 2, {"top": 0, "bottom": S["height"], "whole": S["phrases"]["own"][1] + 300}[to], fit
    else:
        rows = [S["phrases"][k] for k in to]
        left, right = min(r[0] for r in rows), max(r[0] + r[2] for r in rows)
        x, y, s = (left + right) / 2, min(r[1] for r in rows) + 12, min(zoom, w * .9 / (right - left))
    x = min(max(x, w / 2 / s), S["width"] - w / 2 / s)
    y = min(max(y, h / 2 / s), S["height"] - h / 2 / s)
    return x, y, s


def page(c, x, y, w, h, bar, zoom, small):
    top = y + bar
    c.rect(x + 7, y + 7, w, h, SHADOW)
    c.rect(x, y, w, h, "#ffffff")
    c.add(f'<clipPath id="win"><rect x="{x}" y="{top}" width="{w}" height="{h - bar}"/></clipPath><g clip-path="url(#win)">')

    def pose(to):
        px, py, s = view(to, w, h - bar, zoom)
        return f"transform:translate({x + w / 2 - px * s:.1f}px,{top + (h - bar) / 2 - py * s:.1f}px) scale({s:.4f})"

    now, frames = pose("top"), [(0, pose("top"))]
    for leave, arrive, to in TRIPS:
        frames += [(leave, now), (arrive, pose(to))]
        now = pose(to)
    camera = c.anim(frames + [(SECS, now)], SECS, "cubic-bezier(.65,0,.35,1)", pose(["own", "built"]) + ";")
    c.add(f'<g class="{camera}">')
    picture(c, 0, 0, S["width"], S["height"], "story/page.webp")
    for name, (px, py, pw, ph) in S["patches"].items():
        picture(c, px, py, pw, ph, f"story/{name}.webp")
    if small:  # the tag inside the page would sit right behind the real one
        hide = c.anim([(0, "opacity:1"), (21.95, "opacity:1"), (22, "opacity:0"), (SECS - .1, "opacity:0"), (SECS, "opacity:1")], SECS)
        c.rect(540, S["phrases"]["own"][1] + 42, 322, 90, INK, extra=f'class="{hide}"')
    c.add('<g style="mix-blend-mode:multiply">')
    for key, (start, end) in READ.items():
        px, py, pw, ph = S["phrases"][key]
        off, on = "opacity:1;transform:scaleX(0)", "opacity:1;transform:scaleX(1)"
        gone = "opacity:0;transform:scaleX(1)"
        sweep = c.anim([(0, off), (start, off), (end, on), (33.8, on), (34.2, gone), (SECS - .05, gone), (SECS, off)], SECS, "linear",
                       ("" if start < REST else "transform:scaleX(0);") + "transform-box:fill-box;transform-origin:0 0;")
        c.rect(px - 3, py - 3, round(pw + 6, 1), ph + 6, SAGE, r=2, extra=f'class="{sweep}"')
    c.add("</g></g></g>")
    c.rect(x, y, w, bar, WARM)
    for i in range(3):
        c.add(f'<circle cx="{x + 15.5 + i * 13}" cy="{y + bar / 2}" r="3.5" fill="#a9a69f"/>')
    c.text(x + w / 2, y + bar / 2 + 4, "github.com/minhhieple97", "mono", 11.5, "#55554f", anchor="middle")


def phone(c, x, y, screen):
    w, h = screen + 16, round(screen * 16 / 9) + 16
    c.rect(x + 7, y + 7, w, h, SHADOW, r=30)
    c.rect(x, y, w, h, "#0a0a08", r=30)
    c.add(f'<clipPath id="glass"><rect x="{x + 8}" y="{y + 8}" width="{screen}" height="{h - 16}" rx="22"/></clipPath><g clip-path="url(#glass)">')
    stills = S["stills"]
    for i, (start, frame) in enumerate(stills):
        end = stills[i + 1][0] if i + 1 < len(stills) else SECS
        rests = start < REST <= end
        # each frame covers the one before it and stays until the next one has covered it in turn
        on = [(0, "opacity:0"), (start, "opacity:0"), (start + .06, "opacity:1")] if i else [(0, "opacity:1")]
        off = [(end + .1, "opacity:1"), (end + .11, "opacity:0"), (SECS, "opacity:0")] if end < SECS else [(SECS, "opacity:1")]
        c.add(f'<g class="{c.anim(on + off, SECS, rest="" if rests else "opacity:0;")}">')
        picture(c, x + 8, y + 8, screen, h - 16, f"story/f{frame}.webp")
        c.end()
    c.end()
    c.rect(x + .75, y + .75, w - 1.5, h - 1.5, "none", U["dim"], 29.25, 'stroke-width="1.5"')
    frames = [(0, "opacity:0")]
    for hit in sorted([b[2] / 30 for b in S["beats"]] + [28.23, 29.2]):
        frames += [(hit - .01, "opacity:0"), (hit, "opacity:1"), (hit + .4, "opacity:0")]
    c.rect(x + 1.5, y + 1.5, w - 3, h - 3, "none", SAGE, 28.5, f'stroke-width="3" class="{c.anim(frames + [(SECS, "opacity:0")], SECS, rest="opacity:0;")}"')


def player(c, x, y, w):
    left, right = x + 42, x + w - 42
    px = lambda f: left + (right - left) * f / (SECS * 30)
    bars = "".join(f'<rect x="{px(a):.1f}" y="{y - 7}" width="{px(b) - px(a) - 3:.1f}" height="4"/>' for a, b, _ in S["beats"])
    c.add(f'<clipPath id="bars">{bars}</clipPath><g fill="{LINE}">{bars}</g><g clip-path="url(#bars)">')
    done = c.anim([(0, "transform:scaleX(0)"), (SECS, "transform:scaleX(1)")], SECS, rest=f"transform:scaleX({REST / SECS:.3f});transform-box:fill-box;transform-origin:0 0;")
    c.rect(round(left, 1), y - 7, round(right - left, 1), 4, SAGE, extra=f'class="{done}"')
    c.end()
    c.add(f'<clipPath id="clock"><rect x="{x - 2}" y="{y - 13}" width="40" height="18"/></clipPath><g clip-path="url(#clock)">')
    step = 24
    tick = c.anim([(s, f"transform:translateY({-s * step}px)") for s in range(35)] + [(SECS, f"transform:translateY({-34 * step}px)")], SECS, "step-end",
                  f"transform:translateY({-int(REST) * step}px);")
    c.add(f'<g class="{tick}">')
    for s in range(35):
        c.text(x, y + s * step, f"0:{s:02}", "mono", 12, PAPER)
    c.add("</g></g>")
    c.text(x + w, y, "0:34", "mono", 12, U["soft"], anchor="end")


def headline(c, x, y, size):
    w = c.text(x, y, "Long story, ", "serif", size, PAPER, -size * .012)
    x += w - size * .012
    w = c.text(x, y, "short.", "italic", size, PAPER, -size * .012)
    off, on, gone = "opacity:1;transform:scaleX(0)", "opacity:1;transform:scaleX(1)", "opacity:0;transform:scaleX(1)"
    n = c.anim([(0, off), (2.13, off), (2.6, on), (5.2, on), (5.45, gone), (31.9, gone), (31.97, off), (32.5, on), (34.1, on), (34.35, gone), (SECS, gone)],
               SECS, "ease-out", "opacity:0;transform-box:fill-box;transform-origin:0 0;")
    c.rect(round(x, 1), y + size * .19, round(w, 1), 2.5, SAGE, extra=f'class="{n}"')


def story_panel(name, w, h, margin, label, title, dots, window, body, tag, bar):
    small = w < 500
    c = Canvas(w, h, *STORY)
    c.rect(0, 0, w, h, INK, r=10)
    c.add(f'<pattern id="p" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="{DOTS}"/></pattern>')
    c.rect(*dots, "url(#p)")
    c.rect(.5, .5, w - 1, h - 1, "none", LINE, 10)
    c.text(margin, label, "ANYTHING TO SHORT", "monom", 12.5, U["soft"], 1.1)
    headline(c, margin - 2, *title)
    page(c, *window, small)
    if not small:
        x, y = window[0] + window[2], window[1] + window[4] + (window[3] - window[4]) / 2
        c.line(f"M{x} {y}H{body[0]}", SAGE, 1.5)
        c.add(f'<circle cx="{x}" cy="{y}" r="4" fill="{SAGE}"/>')
    phone(c, *body)
    c.tag(*tag, "THIS PAGE, PLAYING", THEMES["dark"])
    player(c, margin, bar, w - 2 * margin)
    c.save(name)


def story():
    story_panel("long-story-short.svg", 840, 560, 44, 57, (122, 66), (478, 20, 342, 478), (44, 152, 466, 328, 28, 1.3), (548, 44, 236), (522, 27), 533)
    story_panel("long-story-short-mobile.svg", 400, 800, 22, 44, (92, 47), (0, 330, 400, 420), (22, 118, 356, 218, 26, 1.12), (74, 312, 236), (50, 296), 778)
