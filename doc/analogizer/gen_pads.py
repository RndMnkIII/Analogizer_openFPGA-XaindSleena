#!/usr/bin/env python3
"""Draws the SNAC controllers of Analogizer.md, one SVG each, with the Pocket
control that every button gives.  No logos or product names on the drawings.

    python3 doc/analogizer/gen_pads.py
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent
W, H = 800, 460
FONT = "Helvetica, Arial, 'DejaVu Sans', sans-serif"


# ------------------------------------------------------------------ primitives
def rect(x, y, w, h, fill, r=0, stroke="none", sw=1.5, extra=""):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}" {extra}/>')


def circle(x, y, r, fill, stroke="none", sw=1.5, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def path(d, fill, stroke="none", sw=1.5):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'


def text(x, y, s, size=14, fill="#fff", weight="bold", anchor="middle"):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}">{s}</text>')


def cross(x, y, arm, wide, fill, stroke="none"):
    a, w = arm, wide / 2
    return path(f"M{x-w},{y-a} H{x+w} V{y-w} H{x+a} V{y+w} H{x+w} V{y+a} H{x-w} V{y+w} "
                f"H{x-a} V{y-w} H{x-w} Z", fill, stroke, 3)


def pill(x, y, w, h, fill, angle=0):
    return rect(x - w / 2, y - h / 2, w, h, fill, h / 2, extra=f'transform="rotate({angle} {x} {y})"')


def button(x, y, r, fill, label="", lfill="#fff", stroke="#00000055"):
    s = circle(x, y, r, fill, stroke, 2)
    if label:
        s += text(x, y + r * 0.36, label, round(r * 1.0), lfill)
    return s


def callout(cx, cy, tx, ty, label):
    """Label chip centred on (cx, cy) with a leader line to the button at (tx, ty)."""
    w = 9 * len(label) + 18
    return (f'<line x1="{cx}" y1="{cy}" x2="{tx}" y2="{ty}" stroke="#374151" stroke-width="1.6"/>'
            + circle(tx, ty, 4, "#111827", "#ffffff", 1.5),
            rect(cx - w / 2, cy - 14, w, 28, "#1f2937", 7, "#ffffff", 1)
            + text(cx, cy + 5, label, 15))


# drawings whose controller needs the Analogizer A/B switch in B; all the others use A
SWITCH_B = {"pad_psx", "pad_sms", "pad_md3", "pad_md6", "gun_phaser", "gun_guncon"}


def save(name, body, calls, title):
    pos = "B" if name in SWITCH_B else "A"
    body += (rect(14, 14, 138, 32, "#b45309" if pos == "B" else "#1d4ed8", 8)
             + text(83, 35, f"A/B switch: {pos}", 15))
    title += f" (A/B switch {pos})"
    lines = "".join(l for l, _ in calls)
    chips = "".join(c for _, c in calls)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           f'role="img" aria-label="{title}"><title>{title}</title>'
           + rect(1, 1, W - 2, H - 2, "#eef0f4", 16, "#cfd4dc") + body + lines + chips + "</svg>\n")
    (OUT / f"{name}.svg").write_text(svg, encoding="utf-8", newline="\n")


# ------------------------------------------------------------------ controllers
def db15():
    b = rect(178, 150, 444, 222, "#17171a", 18, "#000")
    b += rect(192, 164, 416, 194, "#24242a", 12)
    b += circle(285, 268, 48, "#101013", "#4b4b55", 3)
    b += circle(285, 268, 16, "#9ca0a8")
    b += circle(285, 262, 31, "#d4202c", "#7d0f17", 2) + circle(276, 252, 8, "#ff8a8a")
    for x, y, col, lab in ((412, 302, "#d8232a", "A"), (464, 270, "#f2c417", "B"),
                           (522, 258, "#1f9d4c", "C"), (580, 266, "#2456c8", "D")):
        b += circle(x, y, 29, "#b9bcc4") + button(x, y, 23, col, lab)
    for x in (362, 438):
        b += circle(x, 190, 15, "#8d9099") + circle(x, 190, 11, "#3a3a42")
    save("pad_db15", b, [
        callout(90, 268, 250, 268, "Stick → D-pad"),
        callout(300, 100, 362, 190, "SELECT"),
        callout(500, 100, 438, 190, "START"),
        callout(372, 420, 412, 323, "A → A"),
        callout(478, 420, 464, 291, "B → B"),
        callout(584, 420, 522, 279, "C → X"),
        callout(712, 266, 601, 266, "D → Y"),
    ], "DB15 arcade stick: button mapping")


def nes():
    b = rect(200, 142, 400, 180, "#c9c8c4", 12, "#8f8e8a")
    b += rect(214, 172, 372, 138, "#1c1c1f", 6)
    for y in (184, 204, 224):
        b += rect(346, y, 108, 11, "#8e8d89", 4)
    b += cross(264, 248, 40, 28, "#0b0b0d", "#8e8d89")
    b += circle(264, 248, 8, "#1c1c1f")
    b += rect(338, 248, 124, 40, "#c9c8c4", 6)
    for x in (370, 430):
        b += pill(x, 268, 36, 14, "#2a2a2e")
    for x in (499, 553):
        b += rect(x - 24, 236, 48, 48, "#c9c8c4", 6) + button(x, 260, 19, "#c4212b")
    save("pad_nes", b, [
        callout(90, 248, 232, 248, "D-pad"),
        callout(322, 390, 370, 270, "SELECT"),
        callout(440, 390, 430, 270, "START"),
        callout(560, 390, 499, 268, "B → B"),
        callout(708, 260, 564, 260, "A → A"),
    ], "NES-style pad: button mapping")


def snes():
    b = rect(222, 136, 126, 36, "#9d9ea8", 16, "#6f707a") + rect(452, 136, 126, 36, "#9d9ea8", 16, "#6f707a")
    for x in (288, 512):
        b += circle(x, 240, 94, "#cbccd1", "#8d8e96", 2)
    b += rect(288, 152, 224, 146, "#cbccd1")
    b += f'<line x1="320" y1="152" x2="480" y2="152" stroke="#8d8e96" stroke-width="2"/>'
    b += f'<line x1="362" y1="298" x2="438" y2="298" stroke="#8d8e96" stroke-width="2"/>'
    b += circle(288, 240, 56, "#b9bac1") + cross(288, 240, 40, 27, "#3b3b42")
    b += circle(512, 240, 72, "#a9aab4")
    for x, y, col, lab in ((512, 201, "#2b55b8", "X"), (512, 279, "#e2ae18", "B"),
                           (473, 240, "#1f8a4c", "Y"), (551, 240, "#c4283a", "A")):
        b += button(x, y, 21, col, lab)
    for x in (376, 422):
        b += pill(x, 256, 38, 13, "#4a4a53", -35)
    save("pad_snes", b, [
        callout(120, 110, 250, 150, "L → L1"),
        callout(690, 110, 550, 150, "R → R1"),
        callout(90, 240, 256, 240, "D-pad"),
        callout(330, 390, 376, 258, "SELECT"),
        callout(446, 390, 422, 258, "START"),
        callout(400, 100, 466, 228, "Y → Y"),
        callout(690, 170, 529, 193, "X → X"),
        callout(712, 244, 569, 240, "A → A"),
        callout(640, 390, 524, 296, "B → B"),
    ], "SNES-style pad: button mapping")


def pce2():
    b = rect(196, 146, 408, 182, "#f3f2ee", 30, "#aaa8a0", 2)
    b += circle(276, 240, 56, "#dddcd5") + cross(276, 240, 40, 28, "#1b1b1e")
    for x in (372, 424):
        b += pill(x, 272, 36, 13, "#35353a")
    for x, lab in ((494, "II"), (556, "I")):
        b += rect(x - 17, 182, 34, 14, "#2b2b30", 7) + circle(x - 7, 189, 5, "#d8d7d0")   # turbo switch
        b += button(x, 256, 24, "#2b2b30")
        b += text(x, 304, lab, 17, "#c0392b")
    save("pad_pce2", b, [
        callout(90, 240, 244, 240, "D-pad"),
        callout(300, 390, 372, 274, "SELECT"),
        callout(440, 390, 424, 274, "RUN → START"),
        callout(578, 390, 494, 264, "II → B"),
        callout(712, 256, 568, 256, "I → A"),
    ], "PC Engine 2-button pad: button mapping")


def pce6():
    b = rect(188, 140, 424, 204, "#1d1d21", 42, "#000", 2)
    b += circle(268, 242, 56, "#2d2d33") + cross(268, 242, 40, 28, "#5b5b64")
    for x in (352, 398):
        b += pill(x, 282, 34, 12, "#8a8a94")
    b += rect(364, 180, 44, 15, "#3a3a42", 7) + circle(374, 187, 6, "#b9b9c2")            # 2B/6B switch
    for x, y, r, lab in ((452, 232, 18, "IV"), (502, 220, 18, "V"), (553, 214, 18, "VI"),
                         (462, 284, 22, "III"), (515, 276, 22, "II"), (568, 268, 22, "I")):
        b += button(x, y, r, "#50505a", "", stroke="#a4a4ae") + text(x, y + 5, lab, 14)
    save("pad_pce6", b, [
        callout(90, 242, 236, 242, "D-pad"),
        callout(234, 396, 352, 284, "SELECT"),
        callout(370, 396, 398, 284, "RUN → START"),
        callout(382, 92, 452, 217, "IV → Y"),
        callout(512, 92, 502, 205, "V → L1"),
        callout(660, 130, 564, 202, "VI → R1"),
        callout(490, 396, 462, 303, "III → X"),
        callout(610, 396, 515, 295, "II → B"),
        callout(712, 268, 586, 268, "I → A"),
    ], "PC Engine 6-button pad: button mapping")


def psx():
    b = rect(218, 122, 86, 30, "#6c6e75", 9) + rect(496, 122, 86, 30, "#6c6e75", 9)       # L2 R2
    b += rect(212, 148, 98, 26, "#85878e", 9) + rect(490, 148, 98, 26, "#85878e", 9)      # L1 R1
    b += path("M262,166 H538 C590,162 626,190 638,250 C650,312 662,384 622,394 "
              "C586,402 560,352 522,328 H278 C240,352 214,402 178,394 C138,384 150,312 162,250 "
              "C174,190 210,162 262,166 Z", "#b4b6bc", "#7d7f86", 2)
    for x in (248, 552):
        b += circle(x, 232, 58, "#a3a5ac")
    for d in ("M236,194 H260 V208 L248,222 L236,208 Z", "M236,270 H260 V256 L248,242 L236,256 Z",
              "M210,220 V244 H224 L238,232 L224,220 Z", "M286,220 V244 H272 L258,232 L272,220 Z"):
        b += path(d, "#34353b")
    for x, y in ((552, 196), (588, 232), (552, 268), (516, 232)):
        b += circle(x, y, 18, "#2f3036")
    b += path("M552,185 L562,203 H542 Z", "none", "#43c98a", 3)                            # triangle
    b += circle(588, 232, 8.5, "none", "#ef5b62", 3)                                       # circle
    b += path("M544,260 L560,276 M560,260 L544,276", "none", "#86aaf0", 3)                 # cross
    b += rect(508, 224, 16, 16, "none", 1, "#e58fc4", 3)                                   # square
    b += rect(358, 222, 26, 12, "#34353b", 2) + path("M416,221 L442,229 L416,237 Z", "#34353b")
    b += circle(400, 256, 8, "#8f9198") + circle(400, 274, 3.5, "#e0453c")                 # analog + LED
    for x in (330, 470):
        b += circle(x, 298, 38, "#2b2c31") + circle(x, 298, 25, "#46474e", "#5d5e66", 2)
    save("pad_psx", b, [
        callout(110, 100, 232, 134, "L2 → L2"),
        callout(100, 156, 226, 161, "L1 → L1"),
        callout(690, 100, 568, 134, "R2 → R2"),
        callout(700, 156, 574, 161, "R1 → R1"),
        callout(80, 232, 214, 232, "D-pad"),
        callout(330, 100, 371, 224, "SELECT"),
        callout(452, 100, 426, 227, "START"),
        callout(722, 200, 560, 194, "Triangle → X"),
        callout(726, 250, 602, 236, "Circle → A"),
        callout(700, 322, 564, 272, "Cross → B"),
        callout(566, 62, 512, 226, "Square → Y"),
        callout(290, 428, 326, 306, "Left stick → D-pad (analog mode)"),
    ], "PlayStation-style dual analog pad: button mapping")


def n64():
    b = rect(214, 144, 92, 30, "#73757b", 11) + rect(494, 144, 92, 30, "#73757b", 11)     # L R
    b += path("M216,162 C300,138 500,138 584,162 C636,184 652,286 632,362 C618,400 578,396 562,356 "
              "C546,312 524,290 484,290 C458,290 442,304 437,334 L430,398 C426,426 374,426 370,398 "
              "L363,334 C358,304 342,290 316,290 C276,290 254,312 238,356 C222,396 182,400 168,362 "
              "C148,286 164,184 216,162 Z", "#adafb4", "#75777e", 2)
    b += circle(248, 224, 48, "#9b9da3") + cross(248, 224, 34, 23, "#56585f")
    b += circle(400, 208, 16, "#c8302c", "#7d1a17", 2)
    b += path("M383,276 H417 L440,299 V327 L417,350 H383 L360,327 V299 Z", "#8b8d93", "#6b6d74", 2)
    b += circle(400, 313, 20, "#d3d5da", "#73757b", 3) + circle(400, 313, 8, "#b9bbc1")
    b += button(480, 236, 19, "#1d8f52", "B") + button(520, 274, 24, "#2f5fc4", "A")
    for x, y in ((562, 196), (538, 222), (586, 222), (562, 248)):
        b += button(x, y, 13, "#eab81b")
    b += (rect(372, 364, 56, 26, "none", 9, "#4b4d54", 2, 'stroke-dasharray="6 4"')
          + text(400, 382, "Z", 15, "#33353b"))
    save("pad_n64", b, [
        callout(100, 130, 232, 156, "L → L1"),
        callout(84, 224, 222, 224, "D-pad"),
        callout(330, 70, 400, 200, "START"),
        callout(448, 70, 478, 219, "B → B"),
        callout(560, 70, 540, 214, "C-Left → X"),
        callout(678, 70, 562, 188, "C-Up → Y"),
        callout(712, 140, 572, 156, "R → R1"),
        callout(716, 212, 594, 222, "C-Right → R2"),
        callout(716, 274, 570, 254, "C-Down → L2"),
        callout(708, 344, 537, 288, "A → A"),
        callout(236, 428, 388, 320, "Stick → D-pad"),
        callout(560, 428, 426, 386, "Z (underneath) → SELECT"),
    ], "Nintendo 64-style pad: button mapping")


# ------------------------------------------------------------------ SEGA pads
def sms():
    b = rect(178, 148, 444, 188, "#17171a", 16, "#000", 2)
    b += rect(192, 162, 416, 160, "none", 8, "#c4282d", 3)
    b += rect(216, 182, 120, 120, "#0c0c0e", 14, "#3b3b42", 2)                    # square D-pad
    b += cross(276, 242, 48, 34, "#26262b", "#4a4a53") + circle(276, 242, 13, "#0c0c0e", "#4a4a53", 2)
    for x, lab, sub in ((462, "1", "START"), (546, "2", "")):
        b += rect(x - 34, 208, 68, 68, "#232328", 8) + button(x, 242, 25, "#0e0e10", stroke="#6b6b74")
        b += text(x - (20 if sub else 0), 304, lab, 18, "#e8434a")
        if sub:
            b += text(x + 14, 303, sub, 12, "#e8434a")
    save("pad_sms", b, [
        callout(90, 242, 230, 242, "D-pad"),
        callout(420, 398, 462, 256, "1 → B"),
        callout(592, 398, 546, 256, "2 → A"),
        callout(400, 74, 504, 226, "1 + 2 held 0.5 s → START (pause)"),
    ], "Master System-style pad: button mapping")


def _md_body(d):
    return path(d, "#18181b", "#000", 2)


def md3():
    b = _md_body("M262,150 C330,132 470,132 538,150 C606,164 652,214 650,286 C648,352 612,386 576,378 "
                 "C536,370 522,318 468,306 C430,298 370,298 332,306 C278,318 264,370 224,378 "
                 "C188,386 152,352 150,286 C148,214 194,164 262,150 Z")
    b += circle(262, 238, 66, "#222227", "#3d3d45", 2) + circle(262, 238, 54, "#101013")
    b += cross(262, 238, 45, 30, "#2e2e35", "#55555f") + circle(262, 238, 9, "#101013")
    b += pill(486, 188, 42, 15, "#8f9098", -18) + text(486, 170, "START", 11, "#d0d1d6")
    for x, y, lab in ((470, 270, "A"), (526, 250, "B"), (580, 224, "C")):
        b += button(x, y, 24, "#2b2b31", lab, stroke="#8f9098")
    save("pad_md3", b, [
        callout(90, 238, 220, 238, "D-pad"),
        callout(410, 72, 482, 188, "START → START"),
        callout(420, 414, 468, 288, "A → B"),
        callout(560, 414, 528, 268, "B → B"),
        callout(712, 224, 598, 224, "C → A"),
    ], "Mega Drive 3-button-style pad: button mapping")


def md6():
    b = rect(478, 134, 92, 30, "#6c6e75", 11)                                      # MODE shoulder
    b += _md_body("M278,152 C340,136 460,136 522,152 C586,166 634,214 632,276 C630,338 596,366 562,360 "
                  "C524,352 506,316 456,308 C420,302 380,302 344,308 C294,316 276,352 238,360 "
                  "C204,366 170,338 168,276 C166,214 214,166 278,152 Z")
    b += circle(270, 236, 62, "#222227", "#3d3d45", 2) + circle(270, 236, 50, "#101013")
    b += cross(270, 236, 42, 28, "#2e2e35", "#55555f") + circle(270, 236, 8, "#101013")
    b += pill(398, 216, 40, 14, "#8f9098", -18) + text(398, 199, "START", 11, "#d0d1d6")
    for x, y, lab in ((462, 228, "X"), (504, 208, "Y"), (548, 196, "Z")):
        b += button(x, y, 15, "#5a5b63", lab, stroke="#a4a4ae")
    for x, y, lab in ((478, 278, "A"), (528, 260, "B"), (578, 244, "C")):
        b += button(x, y, 22, "#2b2b31", lab, stroke="#8f9098")
    save("pad_md6", b, [
        callout(90, 236, 230, 236, "D-pad"),
        callout(236, 84, 396, 216, "START → START"),
        callout(668, 90, 546, 141, "MODE: not used"),
        callout(400, 98, 455, 220, "X: not used"),
        callout(510, 54, 504, 197, "Y → B"),
        callout(706, 160, 558, 189, "Z → A"),
        callout(388, 414, 474, 295, "A → B"),
        callout(512, 414, 528, 280, "B → B"),
        callout(712, 262, 596, 250, "C → A"),
    ], "Mega Drive 6-button-style pad: button mapping")


# ------------------------------------------------------------------ light guns
def phaser():
    ink, detail = "#19191d", "#35353d"
    b = path("M566,414 C600,446 660,452 722,428", "none", "#19191d", 9)                 # cable
    b += path("M186,150 L198,128 H216 L222,150 H236 V136 H470 V150 H512 V132 H546 L556,150 "
              "H590 L624,176 L618,214 L588,232 L606,252 L596,262 L640,372 L652,376 V404 "
              "L640,414 H532 L520,404 V388 L530,384 L488,268 H330 L312,284 H214 L196,246 "
              "H142 V156 H186 Z", ink, "#000", 2)
    b += rect(136, 164, 30, 74, detail, 4) + rect(136, 182, 12, 36, "#06060a", 3)       # muzzle
    for x in range(246, 462, 24):
        b += rect(x, 141, 12, 6, detail, 1)                                             # sight rib
    b += f'<line x1="170" y1="168" x2="440" y2="168" stroke="{detail}" stroke-width="5"/>'
    for y in (184, 196, 208):                                                           # ribbed side
        b += rect(248, y, 150, 6, detail, 3)
    b += rect(176, 190, 56, 46, detail, 6)
    b += rect(446, 176, 96, 30, "#b3121f", 7, "#55555e", 2) + rect(456, 181, 52, 6, "#ef6a72", 3)  # red window
    b += rect(262, 228, 118, 10, "#e8b923", 2)                                          # yellow lettering
    b += rect(214, 252, 92, 20, detail, 4)
    b += circle(424, 240, 17, detail, "#4a4a54", 2) + circle(424, 240, 6, ink)
    b += path("M338,268 L350,332 L372,346 H486 L508,326 L498,300 L486,306 L478,326 H378 L368,318 "
              "L360,268 Z", ink, "#000", 1.5)                                           # trigger guard
    b += path("M430,268 C428,290 414,304 398,308 C420,318 450,300 454,268 Z", "#5a5a64")
    b += path("M512,268 L576,262 L622,374 L546,384 Z", detail)                          # textured grip
    for i in range(7):
        y = 280 + i * 14
        b += (f'<line x1="{517 + i * 4.9:.0f}" y1="{y + 6}" x2="{579 + i * 5.5:.0f}" y2="{y - 2}" '
              f'stroke="{ink}" stroke-width="4"/>')
    b += f'<line x1="532" y1="394" x2="646" y2="394" stroke="{detail}" stroke-width="4"/>'
    save("gun_phaser", b, [
        callout(176, 84, 142, 200, "Light sensor → aim"),
        callout(262, 410, 424, 298, "Trigger → B (button 1)"),
    ], "Light Phaser-style light gun: controls")


def zapper():
    b = path("M112,172 H152 V160 H172 V172 H430 V232 H172 V244 H112 Z", "#5d5f66", "#3a3b40", 2)   # barrel
    b += rect(112, 184, 12, 36, "#14151a", 3)
    b += path("M300,150 H566 L596,172 L596,226 L560,246 H300 Z", "#c9cac6", "#85877f", 2)
    b += rect(318, 134, 40, 16, "#5d5f66", 3) + rect(540, 134, 24, 16, "#5d5f66", 3)           # sights
    for x in range(452, 540, 18):
        b += rect(x, 168, 8, 56, "#8b8d88", 3)
    b += path("M492,246 H568 L628,378 C634,394 626,402 612,404 L560,410 C546,410 538,404 534,390 Z",
              "#5d5f66", "#3a3b40", 2)
    b += path("M372,246 C370,306 420,318 504,294", "none", "#85877f", 12)
    b += path("M446,246 C444,270 430,282 416,286 C436,294 464,280 470,246 Z", "#e2582b", "#9b3412", 1.5)
    save("gun_zapper", b, [
        callout(150, 98, 118, 202, "Light sensor"),
        callout(300, 396, 438, 274, "Trigger"),
    ], "NES-style light gun: controls")


def guncon():
    b = path("M138,142 H560 L604,160 L612,196 L590,226 H318 V214 H138 Z", "#b7b4ae", "#77746d", 2)  # slide
    b += path("M150,214 H318 V226 H372 V272 H340 V286 H166 L150,268 Z", "#a9a6a0", "#77746d", 2)
    b += rect(128, 156, 14, 44, "#2a2b30", 3)
    b += f'<line x1="150" y1="176" x2="470" y2="176" stroke="#8a877f" stroke-width="3"/>'
    for x in range(492, 556, 10):
        b += f'<line x1="{x}" y1="148" x2="{x + 6}" y2="172" stroke="#8a877f" stroke-width="3"/>'
    for x in (190, 214, 238):
        b += rect(x, 258, 10, 28, "#8a877f", 2)
    b += circle(214, 240, 17, "#cf2a2f", "#7d1418", 2)                                  # A (left side)
    b += path("M492,226 H574 L648,378 C654,394 646,402 632,404 L572,410 C558,410 550,404 546,390 Z",
              "#b7b4ae", "#77746d", 2)
    b += path("M372,262 C366,316 420,328 506,304", "none", "#a9a6a0", 14)
    b += path("M372,226 H492 L500,252 H372 Z", "#a9a6a0")
    b += path("M444,252 C442,274 430,288 414,292 C434,302 468,288 472,252 Z", "#1c1d21")
    save("gun_guncon", b, [
        callout(148, 84, 134, 178, "Light sensor"),
        callout(190, 386, 210, 247, "A: left side.  B: right side"),
        callout(440, 430, 448, 290, "Trigger"),
    ], "G-Con-style light gun: controls")


# ------------------------------------------------------------------ keyboard
def keyboard():
    P1, P2, SYS = "#2563eb", "#d97706", "#15803d"
    used = {"LCtrl": (P1, "B1"), "LAlt": (P1, "B2"), "↑": (P1, "↑"), "↓": (P1, "↓"), "←": (P1, "←"),
            "→": (P1, "→"), "R": (P2, "↑"), "F": (P2, "↓"), "D": (P2, "←"), "G": (P2, "→"),
            "A": (P2, "B1"), "S": (P2, "B2"), "5": (SYS, "COIN1"), "6": (SYS, "COIN2"),
            "1": (SYS, "START1"), "2": (SYS, "START2"), "P": (SYS, "PAUSE")}
    b = rect(20, 70, 760, 300, "#d5d8de", 14, "#9aa0aa")

    def key(x, y, w, name):
        col, role = used.get(name, ("#fbfbfc", ""))
        s = rect(x, y, w - 4, 48, col, 6, "#8a909b", 1)
        if role == name:
            s += text(x + (w - 4) / 2, y + 30, name, 16)
        elif role:
            s += text(x + (w - 4) / 2, y + 19, name, 14) + text(x + (w - 4) / 2, y + 39, role, 9.5)
        else:
            s += text(x + (w - 4) / 2, y + 30, name, 13, "#4b5563", "normal")
        return s

    rows = ((34, 86, [("`", 40)] + [(c, 44) for c in "1234567890-="] + [("⌫", 68)]),
            (34, 138, [("Tab", 62)] + [(c, 44) for c in "QWERTYUIOP[]"] + [("\\", 46)]),
            (34, 190, [("Caps", 74)] + [(c, 44) for c in "ASDFGHJKL;'"] + [("Enter", 78)]),
            (34, 242, [("Shift", 96)] + [(c, 44) for c in "ZXCVBNM,./"] + [("Shift", 100)]),
            (34, 294, [("LCtrl", 66), ("Win", 52), ("LAlt", 56), ("Space", 250), ("AltGr", 56), ("Ctrl", 66)]))
    for x, y, keys in rows:
        for name, w in keys:
            b += key(x, y, w, name)
            x += w
    b += key(680, 242, 32, "↑")
    for i, name in enumerate("←↓→"):
        b += key(648 + 32 * i, 294, 32, name)
    for x, col, lab in ((190, P1, "Player 1"), (340, P2, "Player 2"), (490, SYS, "System")):
        b += rect(x, 398, 22, 22, col, 5) + text(x + 32, 414, lab, 16, "#1f2937", "normal", "start")
    b += text(400, 42, "PS/2 keyboard", 18, "#1f2937")
    save("keyboard_ps2", b, [], "PS/2 keyboard: keys used by the core")


if __name__ == "__main__":
    for draw in (db15, nes, snes, pce2, pce6, psx, n64, keyboard,
                 sms, md3, md6, phaser, zapper, guncon):
        draw()
