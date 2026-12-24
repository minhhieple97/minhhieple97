"""Draws the animated profile images: assets/{hero,brief,part,skills,own}-*.svg.

Text is converted to outlines, so edit the copy here and rebuild:

    uv run --with fonttools --with uharfbuzz tools/build_assets.py

Fonts (Newsreader and DM Mono, both OFL) are downloaded once into ~/.cache.
Every animation rests on a complete picture for visitors who prefer reduced motion.
"""
from canvas import INK, PAPER, THEMES, Canvas

UNDER = dict(line="#3d3e37", card="#1d1e19", text=PAPER, soft="#b4b2ab", dim="#5b5d55", sage="#a9c2bb")
U = UNDER
LAYERS = ["Web app", "AI services", "Backend", "Infrastructure"]


def dots(c, t, x, y, w, h):
    c.add(f'<pattern id="p" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="{t["dots"]}"/></pattern>')
    c.rect(x, y, w, h, "url(#p)")


# ---------------------------------------------------------------- hero

HERO = ("Minh Hiep Le, Full Stack Software Engineer on klarva by KLAR.ai",
        "Headline: The one who helps make it all work. Beside it, four switches turn on one by one, "
        "web app, AI services, backend and infrastructure, and then a brief is ready.")


def headline(c, t, x, y, size, lead):
    c.text(x, y, "The one who", "serif", size, t["text"], -size * .012)
    c.text(x, y + lead, "helps make it", "serif", size, t["text"], -size * .012)
    w = c.text(x, y + 2 * lead, "all work.", "italic", size, t["text"], -size * .012)
    on, off = "stroke-dashoffset:0", f"stroke-dashoffset:{w:.0f}"
    n = c.anim([(0, off), (4, off), (4.7, on), (8.6, on), (9, off)], 9, "ease-out", f"stroke-dasharray:{w:.0f};")
    c.line(f"M{x} {y + 2 * lead + size * .19:.1f}h{w:.0f}", t["sage"], 2.5, f'class="{n}"')


def switchboard(c, t, x, y, w, size):
    row, foot, secs = 50, 66, 9
    h = 4 * row + foot
    c.rect(x + 7, y + 7, w, h, t["tag_shadow"])
    c.rect(x, y, w, h, t["top"], t["line"])
    for i, name in enumerate(LAYERS):
        ry, start = y + i * row, .7 + i * .8
        c.text(x + 20, ry + 31, name, "mono", size, t["text"])
        c.line(f"M{x} {ry + row}h{w}", t["line"])
        sx, sy = x + w - 66, ry + 14
        c.rect(sx, sy, 46, 23, t["dots"], r=11.5)
        c.rect(sx, sy, 46, 23, t["sage"], r=11.5, extra=f'class="{c.show(start, 8.4, secs, fade=.2)}"')
        slide = c.show(start, 8.4, secs, "transform:translateX(-23px)", "transform:translateX(0)", .2)
        c.add(f'<circle cx="{sx + 34.5}" cy="{sy + 11.5}" r="8" fill="{t["top"]}" class="{slide}"/>')
    fy = y + 4 * row
    c.group(cls=c.show(4, 8.4, secs, "opacity:.16"))
    c.rect(x, fy, w, foot, t["tag"])
    c.text(x + 20, fy + 41, "A brief is ready.", "italic", 27, t["tag_text"])
    c.end()


def hero(theme):
    t = THEMES[theme]
    c = Canvas(840, 404, *HERO)
    c.rect(.5, .5, 839, 403, t["bg"], t["line"], 10)
    dots(c, t, 468, 20, 354, 366)
    c.text(44, 62, "MINH HIEP LE", "monom", 13, t["text"], 1.3)
    headline(c, t, 42, 142, 70, 68)
    c.text(44, 334, "Full Stack Software Engineer", "mono", 15, t["text"], fit=440)
    c.text(44, 358, "klarva by KLAR.ai", "mono", 15, t["soft"], fit=440)
    switchboard(c, t, 520, 78, 276, 15)
    c.tag(496, 46, "MY PART OF KLARVA", t)
    c.save(f"hero-{theme}.svg")

    c = Canvas(400, 662, *HERO)
    c.rect(.5, .5, 399, 661, t["bg"], t["line"], 10)
    dots(c, t, 18, 336, 366, 306)
    c.text(28, 50, "MINH HIEP LE", "monom", 14, t["text"], 1.3)
    headline(c, t, 26, 116, 60, 58)
    c.text(28, 284, "Full Stack Software Engineer", "mono", 16, t["text"], fit=350)
    c.text(28, 308, "klarva by KLAR.ai", "mono", 16, t["soft"], fit=350)
    switchboard(c, t, 50, 366, 304, 17)
    c.tag(28, 334, "MY PART OF KLARVA", t, 13)
    c.save(f"hero-{theme}-mobile.svg")


# ---------------------------------------------------------------- how a brief gets made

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
         "A signal runs through them in order, and discarded briefs feed back into the AI services. "
         "Terraform, CI/CD, tests, monitoring and Stripe billing sit under everything.")
LOOP_SECS, STEP = 12, 2.2


def lit(c, x, y, w, h, i):
    """A bright border while the signal is at box i. The AI box lights again when feedback arrives."""
    a = i * STEP + .6
    frames = [(0, "opacity:0"), (a, "opacity:0"), (a + .2, "opacity:1"), (a + 1.4, "opacity:1"), (a + 1.7, "opacity:0")]
    if i == 2:
        frames += [(10.2, "opacity:0"), (10.4, "opacity:1"), (11.6, "opacity:1")]
    c.rect(x, y, w, h, "none", U["sage"], 4, f'stroke-width="2" opacity="0" class="{c.anim(frames + [(12, "opacity:0")], LOOP_SECS)}"')


def brief(theme):
    t = THEMES[theme]
    c = Canvas(840, 560, *BRIEF)
    c.add('<clipPath id="r"><rect width="840" height="560" rx="10"/></clipPath><g clip-path="url(#r)">')
    c.rect(0, 0, 840, 214, t["top"])
    c.rect(0, 214, 840, 346, INK)
    c.end()
    c.text(32, 40, "WHAT A SOCIAL TEAM SEES", "monom", 12, t["soft"], 1.1)
    xs = [32 + i * 198 for i in range(4)]
    for i, (x, (head, body)) in enumerate(zip(xs, SEEN)):
        c.text(x, 92, str(i + 1), "italic", 30, t["sage"])
        c.text(x + 22, 92, head, "serif", 25.5, t["text"], fit=150)
        for j, row in enumerate(body):
            c.text(x, 122 + j * 20, row, "mono", 13.5, t["soft"], fit=180)
        c.line(f"M{x + 8} 168V276", t["sage"] if theme == "dark" else "#8d9a96", 1.5)
        c.add(f'<circle cx="{x + 8}" cy="168" r="4" fill="{t["sage"]}"/>')
        c.pulse(f"M{x + 8} 168V214", 46, i * STEP, .35, LOOP_SECS, t["text"], 4)
        c.pulse(f"M{x + 8} 214V276", 62, i * STEP + .25, .4, LOOP_SECS, PAPER, 4)
    c.tag(449, 198, "I WORK DOWN HERE", THEMES["dark"])
    for i, (x, (head, body)) in enumerate(zip(xs, BUILT)):
        c.rect(x, 276, 182, 124, U["card"], U["line"], 4)
        lit(c, x, 276, 182, 124, i)
        c.text(x + 14, 303, head, "monom", 14, U["text"], fit=158)
        for j, row in enumerate(body):
            c.text(x + 14, 329 + j * 20, row, "mono", 13, U["soft"], fit=158)
        if i < 3:
            c.line(f"M{x + 182} 338h16", U["sage"], 1.5)
            c.pulse(f"M{x + 182} 338h16", 16, i * STEP + 1.9, .35, LOOP_SECS, PAPER, 4)
    loop = f"M{xs[3] + 91} 400V434H{xs[2] + 91}V408"
    c.line(loop, U["sage"], 1.5)
    c.line(f"M{xs[2] + 86} 414l5 -7l5 7", U["sage"], 1.5)
    c.pulse(loop, 260, 8.8, 1.5, LOOP_SECS, PAPER, 4)
    c.text(xs[2] + 78, 438, MEMORY, "mono", 13, U["sage"], anchor="end", fit=460)
    c.rect(32, 476, 776, 48, U["card"], U["line"], 4)
    c.text(420, 505, BASE, "mono", 14, U["text"], anchor="middle", fit=740)
    c.rect(.5, .5, 839, 559, "none", t["top_line"], 10)
    c.save(f"brief-{theme}.svg")

    c = Canvas(400, 1010, *BRIEF)
    c.add('<clipPath id="r"><rect width="400" height="1010" rx="10"/></clipPath><g clip-path="url(#r)">')
    c.rect(0, 0, 400, 396, t["top"])
    c.rect(0, 396, 400, 614, INK)
    c.end()
    c.text(28, 44, "WHAT A SOCIAL TEAM SEES", "monom", 14, t["soft"], 1.1)
    for i, (head, body) in enumerate(SEEN):
        y = 92 + i * 76
        c.text(28, y, str(i + 1), "italic", 32, t["sage"])
        c.text(56, y, head, "serif", 29, t["text"])
        c.text(56, y + 24, " ".join(body), "mono", 15, t["soft"], fit=320)
    c.tag(150, 380, "I WORK DOWN HERE", THEMES["dark"], 14)
    for i, (head, body) in enumerate(BUILT):
        y = 444 + i * 104
        c.rect(28, y, 320, 88, U["card"], U["line"], 4)
        lit(c, 28, y, 320, 88, i)
        c.text(44, y + 32, str(i + 1), "italic", 26, U["sage"])
        c.text(68, y + 31, head, "monom", 16, U["text"])
        cut = 1 if i == 3 else 2
        body = [b[0].lower() + b[1:] if b in ("Strict schemas", "Prompt evals", "Content calendar") else b for b in body]
        c.text(44, y + 54, ", ".join(body[:cut]) + ",", "mono", 14.5, U["soft"], fit=296)
        c.text(44, y + 74, ", ".join(body[cut:]), "mono", 14.5, U["soft"], fit=296)
        if i < 3:
            c.line(f"M188 {y + 88}v16", U["sage"], 1.5)
            c.pulse(f"M188 {y + 88}v16", 16, i * STEP + 1.9, .35, LOOP_SECS, PAPER, 4)
    loop = "M348 800H374V696H356"
    c.line(loop, U["sage"], 1.5)
    c.line("M362 691l-7 5l7 5", U["sage"], 1.5)
    c.pulse(loop, 150, 8.8, 1.5, LOOP_SECS, PAPER, 4)
    c.text(28, 878, "A discarded brief and its reason", "mono", 15, U["sage"], fit=344)
    c.text(28, 898, "feed the next one", "mono", 15, U["sage"], fit=344)
    c.rect(28, 920, 344, 66, U["card"], U["line"], 4)
    c.text(200, 948, "Terraform  /  CI/CD  /  tests", "mono", 14.5, U["text"], anchor="middle", fit=320)
    c.text(200, 970, "monitoring  /  Stripe billing", "mono", 14.5, U["text"], anchor="middle", fit=320)
    c.rect(.5, .5, 399, 1009, "none", t["top_line"], 10)
    c.save(f"brief-{theme}-mobile.svg")


# ---------------------------------------------------------------- my part of klarva
# Each art_* draws a 400 x 176 scene on the dark panel.

def art_calendar(c):
    secs, col, left, top = 7, 48, 142, 46
    c.text(28, 34, "BRIEFS", "mono", 12, U["soft"], .8)
    for k in (8, 4, 0):
        c.rect(28 + k, 62 - k, 58, 52, U["card"], U["dim"], 3)
    for i, day in enumerate(["MON", "TUE", "WED", "THU", "FRI"]):
        c.text(left + i * col + 22, 34, day, "mono", 12, U["soft"], .5, "middle")
        for j in range(2):
            c.rect(left + i * col, top + j * 58, 44, 52, "none", U["line"], 3)
    for i, j in ((0, 0), (2, 1), (4, 0)):
        c.rect(left + i * col + 4, top + j * 58 + 4, 36, 44, U["line"], r=2)
    tx, ty = left + 3 * col, top + 58
    glow = c.show(1.7, 3, secs, fade=.2)
    c.rect(tx, ty, 44, 52, "none", U["sage"], 3, f'stroke-width="2" class="{glow}"')
    home = f"translate({36 - tx - 4}px,{66 - ty - 4}px)"
    drag = c.anim([(0, f"opacity:0;transform:{home}"), (.4, f"opacity:1;transform:{home}"), (.9, f"opacity:1;transform:{home}"),
                   (2.4, "opacity:1;transform:translate(0,0)"), (6.2, "opacity:1;transform:translate(0,0)"),
                   (6.6, "opacity:0;transform:translate(0,0)"), (7, f"opacity:0;transform:{home}")], secs, "ease-in-out")
    c.add(f'<g class="{drag}">')
    c.rect(tx + 4, ty + 4, 36, 44, PAPER, r=2)
    for k, w in enumerate((24, 18, 22)):
        c.line(f"M{tx + 10} {ty + 16 + k * 9}h{w}", INK, 2.5)
    c.add(f'<path d="M{tx + 30} {ty + 34}l0 19l5 -5l4 9l4 -2l-4 -8l7 0z" fill="{U["sage"]}" stroke="{INK}" stroke-width="1.5" class="{c.show(.3, 2.8, secs, fade=.2)}"/>')
    c.end()


def art_memory(c):
    secs = 8
    c.text(28, 34, "PAST REASONS", "mono", 12, U["soft"], .8)
    for x, y in ((40, 60), (62, 140), (34, 108), (92, 54), (150, 58), (176, 82), (182, 128), (150, 148), (104, 150), (166, 106)):
        c.add(f'<circle cx="{x}" cy="{y}" r="3.5" fill="{U["dim"]}"/>')
    qx, qy = 108, 100
    for k, (x, y) in enumerate(((78, 80), (132, 78), (92, 124))):
        length = ((x - qx) ** 2 + (y - qy) ** 2) ** .5
        a = .8 + k * .35
        n = c.anim([(0, f"stroke-dashoffset:{length:.0f}"), (a, f"stroke-dashoffset:{length:.0f}"), (a + .4, "stroke-dashoffset:0"),
                    (7.4, "stroke-dashoffset:0"), (7.8, f"stroke-dashoffset:{length:.0f}"), (8, f"stroke-dashoffset:{length:.0f}")],
                   secs, rest=f"stroke-dasharray:{length:.0f};")
        c.line(f"M{qx} {qy}L{x} {y}", U["sage"], 1.5, f'class="{n}"')
        c.add(f'<circle cx="{x}" cy="{y}" r="5" fill="{U["sage"]}"/>')
    ring = c.anim([(0, "opacity:.9;transform:scale(.6)"), (1.6, "opacity:0;transform:scale(2)")], 1.6, "ease-out", "transform-box:fill-box;transform-origin:center;")
    c.add(f'<circle cx="{qx}" cy="{qy}" r="9" fill="none" stroke="{PAPER}" stroke-width="1.5" opacity=".5" class="{ring}"/>'
          f'<circle cx="{qx}" cy="{qy}" r="6" fill="{PAPER}"/>')
    c.line("M200 100h32", U["dim"], 1.5)
    c.line("M226 95l6 5l-6 5", U["dim"], 1.5)
    c.pulse("M200 100h32", 32, 2, .5, secs, PAPER, 3)
    c.rect(246, 20, 130, 138, PAPER, r=3)
    for i, word in enumerate(("WHAT", "WHY", "HOW")):
        y = 42 + i * 42
        c.text(258, y, word, "monom", 12, INK, .6)
        for k, w in enumerate((104, 72)):
            a = 2.5 + i * .9 + k * .4
            n = c.show(a, 7.4, secs, "transform:scaleX(0)", "transform:scaleX(1)", .4, "transform-box:fill-box;transform-origin:left;")
            c.rect(258, y + 8 + k * 8, w, 3.5, "#8d9a96", extra=f'class="{n}"')


def art_queue(c):
    secs = 9
    c.text(28, 34, "QUEUE", "mono", 12, U["soft"], .8)
    c.text(274, 34, "WORKER", "mono", 12, U["soft"], .8, "middle")
    c.text(372, 34, "DONE", "mono", 12, U["soft"], .8, "end")
    c.line("M28 70H240M308 70H372", U["dim"], 1.5)
    c.line("M274 98V124M240 142H130V80", U["dim"], 1.5, 'stroke-dasharray="4 5"')
    c.line("M125 87l5 -7l5 7", U["dim"], 1.5)
    c.rect(240, 44, 68, 54, U["card"], U["sage"], 4)
    c.rect(240, 124, 68, 36, U["card"], U["dim"], 4)
    c.text(118, 146, "RETRY", "mono", 12, U["sage"], .8, "end")
    c.text(322, 146, "FAILED", "mono", 12, U["soft"], .8)

    def message(stops, rest, fill):
        first, last = stops[0], stops[-1]
        at = lambda p, o: f"opacity:{o};transform:translate({p[1]}px,{p[2]}px)"
        frames = [(0, at(first, 0)), (first[0], at(first, 0)), (first[0] + .2, at(first, 1))]
        frames += [(p[0], at(p, 1)) for p in stops[1:]] + [(last[0] + .3, at(last, 0)), (secs, at(last, 0))]
        c.add(f'<rect x="-8" y="-8" width="16" height="16" rx="2" fill="{fill}" transform="translate({rest[0]} {rest[1]})" class="{c.anim(frames, secs)}"/>')

    for k, rest in enumerate(((60, 70), (90, 70), (340, 70))):
        a = k * .8
        message([(a, 36, 70), (a + 2, 274, 70), (a + 2.4, 274, 70), (a + 3.2, 364, 70)], rest, PAPER)
    message([(2.4, 36, 70), (4.3, 274, 70), (4.6, 274, 70), (5, 274, 142), (5.5, 274, 142), (6.3, 130, 142), (6.7, 130, 70),
             (7.6, 274, 70), (7.9, 274, 70), (8.5, 364, 70)], (274, 142), U["sage"])


def art_scale(c):
    secs, base, unit = 8, 148, 20
    c.text(28, 34, "WORKERS", "mono", 12, U["soft"], .8)
    heights = [0, 0, 1, 2, 3, 4, 4, 3, 2, 1, 0, 0]
    c.line(f"M28 {base + 2}H372", U["dim"], 1.5)
    for i, count in enumerate(heights):
        x, start = 30 + i * 29, .4 + i * .4
        n = c.show(start, 7, secs, "opacity:.12", fade=.2)
        for k in range(count):
            c.rect(x, base - (k + 1) * unit, 23, unit - 4, U["sage"] if k == count - 1 else "#6f827d", r=2, extra=f'class="{n}"')
    for x in (30, 349):
        c.text(x + 11, base - 8, "0", "monom", 15, U["text"], anchor="middle")
    sweep = c.anim([(0, "transform:translateX(0);opacity:0"), (.3, "transform:translateX(0);opacity:1"), (5.2, "transform:translateX(344px);opacity:1"),
                    (5.5, "transform:translateX(344px);opacity:0"), (8, "transform:translateX(344px);opacity:0")], secs)
    c.line(f"M28 48V{base + 2}", PAPER, 1.5, f'opacity="0" class="{sweep}"')


PARTS = [(art_calendar, "Web app", "Drag a brief onto the week.", "React / TypeScript / Vite / TanStack Query"),
         (art_memory, "AI services", "A discarded brief teaches the next one.", "LLMs / RAG / embeddings / evals"),
         (art_queue, "Backend", "A failed job comes back and finishes.", "Python / Lambda / Step Functions / SQS"),
         (art_scale, "Infrastructure", "Grows with the work, then back to zero.", "AWS / Terraform / ECS / GitHub Actions")]
PART = ("The four parts of klarva Hiep works on",
        "Four animated scenes. Web app: a brief is dragged onto a weekly calendar. AI services: reasons from discarded briefs are "
        "looked up while a new brief is written. Backend: a failed job is retried from the queue and finishes. "
        "Infrastructure: workers scale up with the load and back down to zero.")


def part(theme):
    t = THEMES[theme]

    def tile(c, x, y, item):
        art, title, caption, skills = item
        i = PARTS.index(item)
        c.rect(x + .5, y + .5, 399, 299, t["bg"], t["line"], 8)
        c.add(f'<clipPath id="t{i}"><path d="M{x} {y + 176}V{y + 8}a8 8 0 0 1 8 -8h384a8 8 0 0 1 8 8v168z"/></clipPath>'
              f'<rect x="{x}" y="{y}" width="400" height="176" fill="{U["card"] if theme == "dark" else INK}" clip-path="url(#t{i})"/>')
        c.group(x, y)
        art(c)
        c.end()
        c.text(x + 28, y + 216, title, "serif", 28, t["text"])
        c.text(x + 28, y + 243, caption, "mono", 14, t["soft"], fit=350)
        c.text(x + 28, y + 272, skills, "monom", 13.5, t["sage"], fit=350)

    c = Canvas(840, 640, *PART)
    for i, item in enumerate(PARTS):
        tile(c, (i % 2) * 440, (i // 2) * 332, item)
    c.h = 632
    c.save(f"part-{theme}.svg")
    c = Canvas(400, 1248, *PART)
    for i, item in enumerate(PARTS):
        tile(c, 0, i * 316, item)
    c.save(f"part-{theme}-mobile.svg")


# ---------------------------------------------------------------- skills

PLACES = ["klarva", "Digital Group", "Audience Serv", "Finhay", "My own time"]
SKILLS = [("Frontend", "React, TypeScript", "", "", "", "React, Next.js"),
          ("Backend", "Python, REST APIs", "NestJS", "", "NestJS", "NestJS"),
          ("AI", "LLMs, RAG, evals", "PR automation", "", "", "Menu reading"),
          ("Compute", "Lambda, ECS Fargate", "Lambda", "Lambda", "", "Workers"),
          ("Queues", "SQS, EventBridge", "RabbitMQ, SQS", "Kinesis", "SQS", "BullMQ"),
          ("Data", "DynamoDB, S3", "DynamoDB, Redis", "DynamoDB", "MongoDB", "PostgreSQL"),
          ("Infrastructure", "Terraform", "AWS CDK", "CloudFront", "", "Docker"),
          ("Payments", "Stripe", "", "", "", "Stripe"),
          ("Testing", "pytest, Playwright", "", "", "", "Playwright")]
SKILL = ("Skills, and where Hiep has used them",
         "A table of nine skills against five places. " + " ".join(
             f"{r[0]}: " + ", ".join(f"{v} at {p}" if p != "My own time" else f"{v} in own projects" for p, v in zip(PLACES, r[1:]) if v) + "." for r in SKILLS))


def skills(theme):
    t = THEMES[theme]
    n, row = len(SKILLS), 40
    c = Canvas(840, 68 + n * row + 12, *SKILL)
    c.rect(.5, .5, 839, c.h - 1, t["bg"], t["line"], 10)
    xs, widths = [164, 336, 468, 606, 702], [168, 126, 122, 90, 122]
    band = U["card"] if theme == "dark" else INK
    c.rect(xs[0] - 14, 0, 172, c.h, band)
    scan = c.anim([(i, f"transform:translateY({min(i, n - 1) * row}px)") for i in range(n + 1)], n * 1.0, "steps(1,end)")
    c.rect(1, 68, 838, row, t["sage"], extra=f'opacity=".2" class="{scan}"')
    for x, w, place in zip(xs, widths, PLACES):
        klarva = place == "klarva"
        c.text(x, 44, place, "italic" if klarva else "serif", 30 if klarva else 17.5, U["text"] if klarva else t["text"], fit=w)
    for i, (name, *used) in enumerate(SKILLS):
        y = 68 + i * row
        c.line(f"M24 {y}H150M322 {y}H816", t["line"], 1)
        c.line(f"M150 {y}H322", U["line"], 1)
        c.text(24, y + 25, name, "monom", 13.5, t["text"], fit=124)
        for x, w, place, value in zip(xs, widths, PLACES, used):
            klarva = place == "klarva"
            if value:
                c.text(x, y + 25, value, "mono", 13, U["sage"] if klarva else t["soft"], fit=w)
            else:
                c.add(f'<circle cx="{x + 4}" cy="{y + 20}" r="2" fill="{t["dots"]}"/>')
    c.save(f"skills-{theme}.svg")

    row = 58
    c = Canvas(400, 70 + n * row + 100, *SKILL)
    c.rect(.5, .5, 399, c.h - 1, t["bg"], t["line"], 10)
    c.add(f'<path d="M0 10a10 10 0 0 1 10 -10H222V{c.h}H10a10 10 0 0 1 -10 -10z" fill="{band}"/>')
    scan = c.anim([(i, f"transform:translateY({min(i, n - 1) * row}px)") for i in range(n + 1)], n * 1.0, "steps(1,end)")
    c.rect(1, 70, 398, row, t["sage"], extra=f'opacity=".2" class="{scan}"')
    c.text(24, 46, "klarva", "italic", 34, U["text"])
    cols = [252, 292, 332, 372]
    for x, short in zip(cols, ("DG", "AS", "FH", "Me")):
        c.text(x, 46, short, "monom", 14, t["text"], anchor="middle")
    for i, (name, klarva, *used) in enumerate(SKILLS):
        y = 70 + i * row
        c.text(24, y + 25, name, "monom", 15, U["text"])
        c.text(24, y + 45, klarva, "mono", 14.5, U["sage"], fit=190)
        for x, value in zip(cols, used):
            fill = f'r="6" fill="{t["sage"]}"' if value else f'r="2.5" fill="{t["dots"]}"'
            c.add(f'<circle cx="{x}" cy="{y + 30}" {fill}/>')
    y = 70 + n * row
    c.text(24, y + 34, "A dot means I've", "mono", 14, U["soft"])
    c.text(24, y + 54, "used it there too", "mono", 14, U["soft"])
    for k, line in enumerate(("DG Digital Group", "AS Audience Serv", "FH Finhay", "Me My own time")):
        c.text(240, y + 24 + k * 19, line, "mono", 13.5, t["soft"], fit=146)
    c.save(f"skills-{theme}-mobile.svg")


# ---------------------------------------------------------------- on my own time
# Each scene is 269 x 150.

def art_stock(c):
    secs = 8
    for k in range(20):
        x, y = 54 + (k % 5) * 34, 22 + (k // 5) * 29
        c.rect(x, y, 26, 21, "none", U["dim"], 3)
        c.rect(x, y, 26, 21, U["sage"], r=3, extra=f'opacity="0" class="{c.anim([(0, "opacity:1"), (.8 + k * .18, "opacity:1"), (.95 + k * .18, "opacity:0"), (7.6, "opacity:0"), (8, "opacity:1")], secs)}"')
    c.group(cls=c.show(4.6, 7.4, secs, fade=.15))
    c.rect(76, 58, 126, 36, INK)
    c.rect(72, 54, 126, 36, PAPER)
    c.text(135, 77, "SOLD OUT", "monom", 15, INK, 1, "middle")
    c.end()


def art_cards(c):
    secs = 6
    c.add(f'<path d="M36 18h146a5 5 0 0 1 5 5v28a5 5 0 0 1 -5 5H52l-12 10v-10h-4a5 5 0 0 1 -5 -5v-28a5 5 0 0 1 5 -5z" fill="{PAPER}"/>')
    c.text(44, 42, "Five minutes?", "mono", 14.5, INK)
    c.text(198, 42, "22:30", "mono", 13, U["soft"])
    for k, x in enumerate((44, 107, 170)):
        lift = [(0, "transform:translateY(0)"), (.5 + k * 1.8, "transform:translateY(0)"), (.9 + k * 1.8, "transform:translateY(-14px)"),
                (1.7 + k * 1.8, "transform:translateY(-14px)"), (2.1 + k * 1.8, "transform:translateY(0)"), (6, "transform:translateY(0)")]
        c.add(f'<g class="{c.anim(lift, secs, "ease-in-out")}">')
        c.rect(x, 90, 55, 80, U["card"], U["sage"], 4, 'stroke-width="1.5"')
        c.line(f"M{x + 11} 108h33M{x + 11} 118h24M{x + 11} 128h29", U["sage"], 2.5)
        c.end()


def art_menu(c):
    secs = 6
    c.rect(38, 18, 78, 114, PAPER, r=2)
    for k in range(5):
        c.line(f"M50 {38 + k * 19}h{(34, 28, 36, 26, 32)[k]}M96 {38 + k * 19}h8", INK, 2.5)
    beam = c.anim([(0, "transform:translateY(0);opacity:0"), (.3, "transform:translateY(0);opacity:1"), (2.6, "transform:translateY(98px);opacity:1"),
                   (2.9, "transform:translateY(98px);opacity:0"), (6, "transform:translateY(98px);opacity:0")], secs)
    c.rect(30, 24, 94, 4, U["sage"], extra=f'opacity="0" class="{beam}"')
    c.line("M134 75h22M150 70l6 5l-6 5", U["dim"], 1.5)
    c.rect(172, 14, 66, 122, U["card"], U["soft"], 9)
    for k in range(4):
        y = 26 + k * 26
        c.add(f'<g class="{c.show(.7 + k * .5, 5.4, secs, fade=.25)}">')
        c.rect(181, y, 18, 18, U["sage"], r=2)
        c.line(f"M205 {y + 5}h24M205 {y + 13}h15", U["soft"], 2.5)
        c.end()


OWN_ITEMS = [(art_stock, "flash-sale-system", "100 units, none oversold"),
             (art_cards, "office-combat", "Three replies to overtime"),
             (art_menu, "PocketPlate.ai", "Paper menu to storefront")]
OWN = ("Three side projects by Hiep",
       "Three animated scenes. flash-sale-system: a grid of stock empties until it is sold out. office-combat: a 22:30 message "
       "asks for five minutes and three reply cards rise. PocketPlate.ai: a paper menu is scanned into a phone storefront.")


def own(theme):
    t = THEMES[theme]

    def tile(c, x, y, w, k):
        art, title, caption = OWN_ITEMS[k]
        c.rect(x + .5, y + .5, w - 1, 219, t["bg"], t["line"], 8)
        c.add(f'<clipPath id="t{k}"><path d="M{x} {y + 150}V{y + 8}a8 8 0 0 1 8 -8h{w - 16}a8 8 0 0 1 8 8v142z"/></clipPath><g clip-path="url(#t{k})">')
        c.rect(x, y, w, 150, U["card"] if theme == "dark" else INK)
        c.group(x + (w - 269) / 2, y)
        art(c)
        c.end()
        c.end()
        size = 14 if w < 300 else 15.5
        c.text(x + 20, y + 182, title, "serif", 23, t["text"])
        c.text(x + 20, y + 204, caption, "mono", size - 1, t["soft"], fit=w - 36)

    c = Canvas(840, 220, *OWN)
    for k in range(3):
        tile(c, k * 285.5, 0, 269, k)
    c.save(f"own-{theme}.svg")
    c = Canvas(400, 692, *OWN)
    for k in range(3):
        tile(c, 0, k * 236, 400, k)
    c.save(f"own-{theme}-mobile.svg")


if __name__ == "__main__":
    for name in THEMES:
        for draw in (hero, brief, part, skills, own):
            draw(name)
