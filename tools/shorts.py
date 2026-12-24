"""The "on my own time" panels: what Anything To Short makes, how it times a picture to a word, and office-combat.

tools/media holds the footage: clips the app rendered (four moments of each in lite), frames of the short about this page,
and the loudness of its voice. Safari plays animated WebP slowly, so it gets the light contact sheet.
"""
import base64, json, pathlib

from canvas import INK, PAPER, THEMES, Canvas

MEDIA = pathlib.Path(__file__).resolve().parent / "media"
U = dict(line="#3d3e37", card="#1d1e19", text=PAPER, soft="#b4b2ab", dim="#5b5d55", sage="#a9c2bb")


def picture(c, x, y, w, h, name, extra=""):
    data = base64.b64encode((MEDIA / name).read_bytes()).decode()
    c.add(f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" href="data:image/webp;base64,{data}" {extra}/>')


# ---------------------------------------------------------------- the contact sheet

# (clip, what the magnifier says about it, where on the clip it looks), in reading order. Phones get the first nine.
CLIPS = [("bulb", ("Linocut, English", "why habits feel useless at first"), (.6, .36)),
         ("sunburst",),
         ("press",),
         ("blue", ("Blueprint, English", "think before you worry"), (.5, .38)),
         ("ring",),
         ("tug",),
         ("doors", ("Newsprint, Vietnamese", "breaking a bad habit"), (.5, .44)),
         ("brush", ("Chalkboard, Vietnamese", "how a crisis spreads"), (.42, .4)),
         ("coins",),
         ("iceberg", ("Midnight, English", "saying sorry properly"), (.5, .46)),
         ("spotlight",),
         ("tank",),
         ("pie", ("Midnight, Vietnamese", "what a discount costs"), (.6, .4)),
         ("gears",)]
SHEET = ("Shorts made by Anything To Short, playing side by side",
         "A contact sheet of vertical videos, all playing. They come in five hand-drawn styles, in English and Vietnamese. "
         "A magnifying glass moves over them and stops on a few.")
ZOOM, STAY, MOVE = 2.05, 2.7, .8


def sheet_panel(name, w, h, columns, clips, tile, left, top, pitch, lens, size, lite):
    c = Canvas(w, h, *SHEET)
    tw, th = tile
    c.rect(0, 0, w, h, INK, r=10)
    c.text(left, 38, "STRAIGHT FROM THE APP", "monom", size, U["soft"], 1.1)
    # the light version flips through four moments of each clip instead of playing it
    hidden, seen = "opacity:0", "opacity:1"
    flips = [c.anim([(0, hidden), (k, hidden), (k + .12, seen), (k + .98, seen), (min(k + 1.1, 4), hidden), (4, hidden)], 4, rest="opacity:0;")
             for k in (1, 2, 3)] if lite else []
    c.add('<g id="s">')
    spots = []
    for i, (clip, *note) in enumerate(clips):
        x, y = left + (i % columns) * pitch[0], top + (i // columns) * pitch[1]
        c.add(f'<clipPath id="k{i}"><rect x="{x}" y="{y}" width="{tw}" height="{th}" rx="5"/></clipPath>')
        if lite:
            c.add(f'<g clip-path="url(#k{i})">')
            picture(c, x, y, tw, th, f"lite/{clip}-0.webp")
            for k, flip in enumerate(flips, 1):
                picture(c, x, y, tw, th, f"lite/{clip}-{k}.webp", f'class="{flip}" style="animation-delay:-{i * .57 % 4:.2f}s"')
            c.end()
        else:
            picture(c, x, y, tw, th, f"{clip}.webp", f'clip-path="url(#k{i})"')
        if note:
            text, (fx, fy) = note
            cx, cy = x + tw * fx, y + th * fy
            spots.append((min(max(cx, lens + 12), w - lens * .707 - 52), max(cy, lens + 52), cx, cy, text))
    c.end()
    secs = len(spots) * (STAY + MOVE)
    at = lambda i: i * (STAY + MOVE)
    stops = [(t, spot) for i, spot in enumerate(spots) for t in (at(i), at(i) + STAY)] + [(secs, spots[0])]
    ease = "cubic-bezier(.6,0,.3,1)"
    glide = c.anim([(t, f"transform:translate({x:.1f}px,{y:.1f}px)") for t, (x, y, *_) in stops], secs, ease)
    inner = c.anim([(t, f"transform:translate({-x * ZOOM:.1f}px,{-y * ZOOM:.1f}px)") for t, (_, _, x, y, _) in stops], secs, ease)
    x0, y0, cx, cy, _ = spots[0]
    c.add(f'<clipPath id="lens"><circle r="{lens}"/></clipPath>')
    c.add(f'<g class="{glide}" transform="translate({x0:.1f} {y0:.1f})">')
    d = lens * .707
    c.add(f'<g fill="none" stroke-linecap="round"><path d="M{d + 5:.0f} {d + 5:.0f}l34 34" stroke="{THEMES["dark"]["tag_shadow"]}" stroke-width="15" transform="translate(5 5)"/>'
          f'<circle r="{lens}" cx="5" cy="5" stroke="{THEMES["dark"]["tag_shadow"]}" stroke-width="7"/>'
          f'<path d="M{d + 5:.0f} {d + 5:.0f}l34 34" stroke="{PAPER}" stroke-width="15"/></g>')
    c.add(f'<g clip-path="url(#lens)"><circle r="{lens}" fill="{INK}"/><g class="{inner}" transform="translate({-cx * ZOOM:.1f} {-cy * ZOOM:.1f})"><use href="#s" transform="scale({ZOOM})"/></g></g>')
    c.add(f'<circle r="{lens}" fill="none" stroke="{PAPER}" stroke-width="6"/></g>')
    for i, (*_, note) in enumerate(spots):
        seen = c.show(at(i) + .05, at(i) + STAY - .1, secs, fade=.25) if i else \
            c.anim([(0, "opacity:1"), (STAY - .1, "opacity:1"), (STAY + .15, "opacity:0"), (secs - .3, "opacity:0"), (secs, "opacity:1")], secs, "ease-in-out")
        c.add(f'<g class="{seen}"' + ("" if i == 0 else ' opacity="0"') + ">")
        kind, topic = note
        if w > 500:
            c.text(w - left, 38, f"{kind}: {topic}", "mono", size + 1, U["text"], anchor="end", fit=540)
        else:
            c.text(left, h - 43, kind, "mono", size, U["soft"])
            c.text(left, h - 22, topic, "mono", size, U["text"], fit=w - 2 * left)
        c.end()
    c.save(name)


def sheet():
    for name, lite in (("shorts", False), ("shorts-lite", True)):
        sheet_panel(f"{name}.svg", 840, 480, 7, CLIPS, (104, 185), 32, 60, (112, 201), 88, 12, lite)
        sheet_panel(f"{name}-mobile.svg", 400, 722, 3, CLIPS[:9], (108, 192), 28, 58, (118, 204), 84, 13, lite)


# ---------------------------------------------------------------- the voice goes first

LINE = [("every", 26.10), ("single", 26.33), ("picture", 26.70), ("on", 27.10), ("a", 27.20), ("word.", 27.27),
        ("Like", 28.10), ("this.", 28.23), ("And", 29.13), ("this.", 29.20), ("And", 30.10), ("this.", 30.17)]
HITS = [(5, "word", "a hammer"), (7, "cut", "a cut"), (9, "picture", "a picture"), (11, "sound", "a sound")]
VOICE = ("The voice comes first, and every picture lands on a word",
         "On top, the recorded voice as a waveform, saying: every single picture on a word. Like this. And this. And this. "
         "Below it, four frames of the short. Each one appears at the moment its word is spoken.")
LEAD, HOLD = .5, 2.4


def voice_panel(name, theme, w, h, split, window, wave, bar, frames, words, readout, size):
    t = THEMES[theme]
    start, end = window
    x0, x1, mid, tall = wave
    secs = round(LEAD + end - start + HOLD, 2)
    at = lambda s: s - start + LEAD
    px = lambda s: x0 + (s - start) * (x1 - x0) / (end - start)
    c = Canvas(w, h, *VOICE)
    c.add(f'<clipPath id="r"><rect width="{w}" height="{h}" rx="10"/></clipPath><g clip-path="url(#r)">')
    c.rect(0, 0, w, split, t["top"])
    c.rect(0, split, w, h - split, INK)
    left = 32 if w > 500 else 28
    c.text(left, 40, "WHAT YOU HEAR", "monom", size, t["soft"], 1.1)
    if w > 500:
        c.text(w - left, 40, f"Seconds {start:.0f} to {end:.0f} of the short above", "mono", size + 1, t["soft"], anchor="end")

    spoken = [(word, s) for word, s in LINE if s >= start]
    hits = [(LINE[i][1], clip, what) for i, clip, what in HITS if LINE[i][1] >= start]
    for row in words:
        x, y, text_size, count = row
        for word, s in spoken[:count]:
            key = any(s == hit for hit, *_ in hits)
            c.add(f'<g class="{c.show(at(s) - .05, secs - .4, secs, "opacity:.28", fade=.12)}">')
            x += c.text(x, y, word, "italic" if key else "serif", text_size, t["sage"] if key else t["text"], -text_size * .01) + text_size * .26
            c.end()
        spoken = spoken[count:]

    data = json.loads((MEDIA / "voice.json").read_text())
    step, thick = bar
    n = int((x1 - x0) / step)
    path = []
    for i in range(n + 1):
        s = start + i * step * (end - start) / (x1 - x0)
        k = (s - data["from"]) * 60
        near = [data["values"][j] for j in range(max(0, int(k - 1)), min(len(data["values"]), int(k + 3)))]
        tallness = max(3, tall * max(near, default=0))
        path.append(f"M{x0 + i * step:.1f} {mid - tallness / 2:.1f}v{tallness:.1f}")
    c.line("".join(path), t["text"], thick, 'stroke-linecap="round"')
    run = [(0, 0), (LEAD, 0), (LEAD + end - start, 1), (secs, 1)]
    cover = c.anim([(s, f"transform:translateX({k * (x1 - x0 + 12):.0f}px)") for s, k in run], secs)
    c.add(f'<g class="{cover}" transform="translate({x1 - x0 + 12:.0f} 0)">')
    c.rect(x0 - 6, mid - tall / 2 - 4, w, tall + 8, t["top"], extra='opacity=".74"')
    c.line(f"M{x0 - 6} {mid - tall / 2 - 8}V{mid + tall / 2 + 8}", t["sage"], 2.5)
    c.end()

    fw, fh, fy = frames
    c.text(left, split + 44 if w > 500 else fy + fh + 30, "WHAT YOU SEE", "monom", size, U["soft"], 1.1)
    for s, clip, what in hits:
        x, hit = px(s), at(s)
        c.line(f"M{x:.1f} {mid + tall / 2 + 10}V{fy}", t["sage"] if theme == "dark" else "#8d9a96", 1.5)
        c.add(f'<circle cx="{x:.1f}" cy="{mid + tall / 2 + 10}" r="4" fill="{t["sage"]}"/>')
        c.pulse(f"M{x:.1f} {mid + tall / 2 + 10}V{fy}", fy - mid - tall / 2 - 10, hit - .12, .16, secs, PAPER, 4)
        c.rect(f"{x:.1f}", fy, fw, fh, U["card"], U["line"], 6)
        pop = c.anim([(0, "opacity:0;transform:scale(.8)"), (hit, "opacity:0;transform:scale(.8)"), (hit + .1, "opacity:1;transform:scale(1.06)"),
                      (hit + .24, "opacity:1;transform:scale(1)"), (secs - .4, "opacity:1;transform:scale(1)"), (secs - .1, "opacity:0;transform:scale(1)"),
                      (secs, "opacity:0;transform:scale(.8)")], secs, "ease-out", "transform-box:fill-box;transform-origin:0 0;")
        c.add(f'<clipPath id="f{clip}"><rect x="{x:.1f}" y="{fy}" width="{fw}" height="{fh}" rx="6"/></clipPath><g class="{pop}">')
        picture(c, f"{x:.1f}", fy, fw, fh, f"hit-{clip}.webp", f'clip-path="url(#f{clip})"')
        flash = c.anim([(0, "opacity:0"), (hit, "opacity:0"), (hit + .08, "opacity:1"), (hit + .9, "opacity:0"), (secs, "opacity:0")], secs)
        c.rect(f"{x:.1f}", fy, fw, fh, "none", PAPER, 6, f'stroke-width="3" opacity="0" class="{flash}"')
        c.end()
        c.add(f'<g class="{c.show(hit, secs - .4, secs, fade=.1)}">')
        c.text(x + 9, split + (26 if w > 500 else 28), what, "mono", size + 1, U["text"])
        c.end()
    if readout:
        x, y = readout
        for k, (s, *_) in enumerate(hits):
            until = at(hits[k + 1][0]) if k + 1 < len(hits) else secs - .4
            last = k + 1 == len(hits)
            c.add(f'<g class="{c.show(at(s) - .02, until - .02, secs, fade=.04)}"' + ("" if last else ' opacity="0"') + ">")
            word = next(word for word, when in LINE if when == s)
            c.text(x, y, word, "italic", 58, U["text"], -.6)
            c.text(x, y + 32, f"at {s:.2f} s", "mono", 15, U["sage"])
            c.end()
    c.end()
    c.rect(.5, .5, w - 1, h - 1, "none", t["top_line"], 10)
    c.save(name)


def voice(theme):
    voice_panel(f"voice-{theme}.svg", theme, 840, 520, 226, (26.0, 31.0), (32, 808, 158, 76), (6, 3), (129, 229, 266),
                [(32, 94, 30.5, 12)], (32, 372), 12)
    voice_panel(f"voice-{theme}-mobile.svg", theme, 400, 532, 260, (27.9, 31.0), (28, 380, 188, 70), (6, 3), (100, 178, 304),
                [(28, 84, 29, 4), (28, 120, 29, 2)], None, 13)


# ---------------------------------------------------------------- office-combat

MESSAGE = ["Can you open the deck and", "fix it tonight? Should take", "five minutes. We present", "Monday."]
METERS = ["Goal", "Rapport", "Boundaries"]
# The game's own cards for this message, and what each does to the three meters. They all start at 50.
CARDS = [(["Laptop", "is closed"], (-4, -27, 24)), (["I'm", "logging on"], (12, 13, -27)), (["Find the", "deadline"], (12, 9, 11))]
COMBAT = ("office-combat, a card game about office politics",
          "At 22:30 a manager asks for a five-minute fix. Three reply cards rise in turn, Laptop is closed, I'm logging on and "
          "Find the deadline, and each one moves the meters for goal, rapport and boundaries.")


def combat_panel(name, theme, w, h, art, bubble, meters, cards, size):
    t = THEMES[theme]
    turn = 3.2
    secs = turn * len(CARDS)
    c = Canvas(w, h, *COMBAT)
    c.rect(.5, .5, w - 1, h - 1, t["bg"], t["line"], 8)
    c.add(f'<clipPath id="art"><path d="M0 {art}V8a8 8 0 0 1 8 -8h{w - 16}a8 8 0 0 1 8 8v{art - 8}z"/></clipPath><g clip-path="url(#art)">')
    c.rect(0, 0, w, art, U["card"] if theme == "dark" else INK)
    bx, by, bw, lead = bubble
    bh = 26 + len(MESSAGE) * lead
    c.add(f'<path d="M{bx + 5} {by}h{bw - 10}a5 5 0 0 1 5 5v{bh - 10}a5 5 0 0 1 -5 5H{bx + 28}l-12 11v-11h-11a5 5 0 0 1 -5 -5v-{bh - 10}a5 5 0 0 1 5 -5z" fill="{PAPER}"/>')
    for i, row in enumerate(MESSAGE):
        c.text(bx + 16, by + 13 + (i + .72) * lead, row, "mono", size, INK, fit=bw - 28)
    c.text(bx + bw - 14, by + bh - 13, "22:30", "mono", size - 1, "#77756e", anchor="end")
    mx, my, mw, gap = meters
    label = c.measure("Boundaries", "mono", size - .5) + 14
    for k, meter in enumerate(METERS):
        y = my + k * gap
        c.text(mx, y + 4, meter, "mono", size - .5, U["soft"])
        c.rect(mx + label, y - 3, mw - label, 7, U["line"], r=3.5)
        steps = [(0, .5)]
        for i, (_, change) in enumerate(CARDS):
            now = .5 + change[k] / 100
            steps += [(i * turn + .55, .5), (i * turn + .95, now), (i * turn + turn - .35, now)]
        bar = c.anim([(s, f"transform:scaleX({v:.2f})") for s, v in steps] + [(secs, "transform:scaleX(.5)")], secs, "ease-in-out",
                     "transform-box:fill-box;transform-origin:0 0;")
        c.rect(mx + label, y - 3, mw - label, 7, U["sage"], r=3.5, extra=f'transform="translate({(mx + label) * .5:.1f} 0) scale(.5 1)" class="{bar}"')
    cx, cy, cw, ch, pitch = cards
    for i, (title, change) in enumerate(CARDS):
        x, a = cx + i * pitch, i * turn
        up, down = "transform:translateY(-14px)", "transform:translateY(0)"
        lift = c.anim([(0, down), (a + .1, down), (a + .5, up), (a + turn - .35, up), (min(a + turn, secs), down), (secs, down)], secs, "ease-in-out")
        c.add(f'<g class="{lift}">')
        c.rect(x, cy, cw, ch, U["card"] if theme == "light" else INK, U["line"], 6)
        c.rect(x, cy, cw, ch, "none", U["sage"], 6, f'stroke-width="2" opacity="0" class="{c.show(a + .2, a + turn - .35, secs, fade=.2)}"')
        for j, row in enumerate(title):
            c.text(x + 14, cy + 32 + j * 24, row, "serif", 21 if w > 500 else 17.5, U["text"], fit=cw - 20)
        for k, value in enumerate(change):
            y = cy + 92 + k * 21
            c.text(x + 14, y, METERS[k] if w > 500 else METERS[k][:1], "mono", size - 1, U["soft"])
            c.text(x + cw - 14, y, f"{'+' if value > 0 else '-'}{abs(value)}", "monom", size - 1, U["sage"] if value > 0 else U["text"], anchor="end")
        c.end()
    c.end()
    left = 28 if w > 500 else 20
    c.text(left, art + 40, "office-combat", "serif", 28, t["text"])
    c.text(left, art + 64, "Three replies to overtime.", "mono", 14, t["soft"])
    c.save(name)


def combat(theme):
    combat_panel(f"office-combat-{theme}.svg", theme, 840, 304, 218, (28, 28, 290, 22), (28, 164, 290, 21), (352, 38, 142, 190, 158), 13.5)
    combat_panel(f"office-combat-{theme}-mobile.svg", theme, 400, 470, 384, (20, 24, 300, 23), (20, 172, 360, 24), (20, 252, 112, 170, 124), 14)
