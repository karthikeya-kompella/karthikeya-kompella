"""Builds assets/banner.svg: F1-themed header with an anime coder and a racing car.

usage: python build_banner.py
Needs Pillow. All art is drawn here, pixel by pixel.
"""
import base64
import io
from pathlib import Path

from PIL import Image, ImageDraw

W, H = 1000, 480
RED, DARK_RED, WHITE, BLACK = "#e10600", "#9b0400", "#ffffff", "#111111"

# anime art grid
GW, GH, CELL, AX, AY = 130, 117, 3, 610, 15
K, D, M, L, S, P = (17, 17, 17), (55, 55, 55), (105, 105, 105), (170, 170, 170), (214, 214, 214), (244, 244, 244)

ROLES = ["Backend and AI engineering", "CS student @ VIT-AP, class of 2028", "Founder @ KNETRA"]

FONT = {
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
}


def canvas(w=GW, h=GH):
    image = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    return image, ImageDraw.Draw(image)


def embed(image, x, y, cell):
    buffer = io.BytesIO()
    image.save(buffer, "PNG", optimize=True)
    data = base64.b64encode(buffer.getvalue()).decode()
    return (f'<image x="{x}" y="{y}" width="{image.width * cell}" height="{image.height * cell}" '
            f'style="image-rendering:pixelated" href="data:image/png;base64,{data}"/>')


def coder():
    """The character: spiky hair, headphones, hoodie, laptop."""
    im, d = canvas()

    def poly(points, fill, line=K):
        d.polygon(points, fill=fill, outline=line)

    # chair
    d.rounded_rectangle((33, 46, 97, 112), 12, fill=D, outline=K)
    d.line((40, 54, 40, 100), fill=M, width=2)
    # hoodie
    poly([(27, 112), (31, 86), (39, 72), (53, 64), (77, 64), (91, 72), (99, 86), (103, 112)], M)
    poly([(30, 112), (34, 88), (41, 76), (45, 112)], D, D)
    poly([(100, 112), (96, 88), (89, 76), (85, 112)], D, D)
    poly([(51, 63), (65, 78), (79, 63), (84, 69), (65, 87), (46, 69)], L)
    d.line((59, 78, 58, 92), fill=P)
    d.line((71, 78, 72, 92), fill=P)
    # neck
    poly([(59, 55), (71, 55), (71, 68), (65, 74), (59, 68)], S)
    d.polygon([(59, 59), (71, 59), (65, 65)], fill=L)
    # face
    poly([(48, 27), (82, 27), (83, 43), (80, 52), (73, 59), (65, 63), (57, 59), (50, 52), (47, 43)], P)
    d.line((79, 44, 77, 52), fill=S, width=2)
    # eyes: heavy lash, dark iris, two sparkles
    for x in (52, 69):
        d.rectangle((x + 1, 40, x + 8, 47), fill=WHITE)
        d.rectangle((x + 2, 40, x + 7, 47), fill=D)
        d.rectangle((x + 3, 42, x + 6, 46), fill=K)
        d.rectangle((x + 2, 41, x + 3, 42), fill=WHITE)
        d.point((x + 6, 45), fill=WHITE)
        d.line((x, 39, x + 9, 39), fill=K, width=2)
        d.line((x + 2, 48, x + 6, 48), fill=M)
    d.line((52, 36, 60, 34), fill=K)
    d.line((70, 34, 78, 36), fill=K)
    d.point([(65, 49), (66, 50)], fill=M)
    d.line((61, 54, 64, 55), fill=K)
    d.line((64, 55, 70, 53), fill=K)
    d.line([(50, 49), (53, 49)], fill=L)
    d.line([(77, 49), (80, 49)], fill=L)
    # headphone band, behind the hair
    d.arc((40, 6, 90, 68), 180, 360, fill=K, width=4)
    # hair
    poly([(45, 45), (41, 33), (37, 34), (43, 25), (39, 17), (49, 19), (50, 7), (59, 14), (66, 3), (71, 13),
          (83, 6), (82, 17), (93, 16), (87, 25), (94, 33), (87, 32), (85, 45), (82, 36), (80, 29),
          (76, 39), (73, 27), (68, 38), (64, 25), (57, 40), (56, 28), (50, 39), (49, 31)], K)
    for streak in ([(48, 20), (55, 15), (60, 17)], [(66, 10), (70, 17), (77, 16)], [(74, 20), (81, 22), (85, 28)]):
        d.line(streak, fill=M)
    d.line([(52, 18), (57, 20)], fill=L)
    d.line([(69, 15), (73, 19)], fill=L)
    # ear cups
    for x in (39, 83):
        d.rounded_rectangle((x, 35, x + 8, 53), 3, fill=D, outline=K)
        d.rectangle((x + 2, 39, x + 3, 48), fill=L)
    d.line([(47, 52), (53, 60), (59, 60)], fill=K)  # microphone boom
    d.rectangle((58, 59, 61, 61), fill=K)
    # desk
    d.rectangle((0, 110, GW, 112), fill=K)
    d.rectangle((0, 113, GW, GH), fill=D)
    # laptop, seen from the back
    poly([(41, 77), (89, 77), (94, 107), (36, 107)], K)
    d.line((43, 79, 87, 79), fill=M)
    d.line([(60, 87), (56, 92), (60, 97)], fill=P, width=2)
    d.line([(70, 87), (74, 92), (70, 97)], fill=P, width=2)
    d.line((67, 86, 63, 98), fill=P, width=2)
    poly([(31, 107), (99, 107), (101, 110), (29, 110)], L)
    # mug
    d.rectangle((113, 97, 122, 109), fill=P, outline=K)
    d.arc((119, 99, 127, 107), 270, 90, fill=K, width=2)
    d.rectangle((114, 101, 121, 104), fill=K)
    return im


def hand(mirror):
    im, d = canvas(20, 14)
    d.polygon([(9, 0), (18, 0), (14, 8), (6, 8)], fill=M, outline=K)  # sleeve cuff
    d.polygon([(5, 6), (14, 6), (15, 11), (12, 13), (3, 13), (2, 10)], fill=S, outline=K)
    for x in (6, 9, 12):
        d.line((x, 10, x, 13), fill=K)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if mirror else im


def car_body():
    """Side view, facing right, 76x22 grid."""
    im, d = canvas(76, 22)
    red, white, black, grey = (225, 6, 0), (255, 255, 255), (17, 17, 17), (120, 120, 120)
    d.rectangle((1, 3, 10, 6), fill=red, outline=black)           # rear wing
    d.rectangle((2, 4, 9, 4), fill=white)
    d.rectangle((3, 7, 5, 15), fill=black)
    d.polygon([(6, 16), (14, 9), (26, 5), (31, 5), (33, 10), (46, 10), (58, 13), (71, 15), (71, 17), (6, 17)],
              fill=red, outline=black)
    d.polygon([(16, 12), (28, 11), (44, 12), (46, 15), (14, 15)], fill=white)
    d.rectangle((33, 6, 38, 10), fill=white, outline=black)       # helmet
    d.rectangle((35, 8, 38, 9), fill=black)
    d.line([(30, 6), (38, 4), (45, 10)], fill=black)               # halo
    d.rectangle((26, 3, 28, 4), fill=black)
    d.polygon([(66, 16), (75, 16), (75, 19), (64, 19)], fill=white, outline=black)  # front wing
    d.line((14, 18, 56, 18), fill=black, width=2)
    d.line((20, 17, 40, 17), fill=grey)
    return im


def wheel(cx, cy):
    return (f'<g transform="translate({cx},{cy})"><circle r="17" fill="{BLACK}"/>'
            f'<circle r="13" fill="none" stroke="{RED}" stroke-width="2"/><circle r="9" fill="#bdbdbd"/>'
            f'<g stroke="{BLACK}" stroke-width="3"><path d="M-9 0H9M0 -9V9"/>'
            f'<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur=".35s" repeatCount="indefinite"/>'
            f'</g><circle r="3" fill="{BLACK}"/></g>')


def car():
    streaks = "".join(f'<rect class="streak" x="{-70 - i * 13}" y="{14 + i * 11}" width="{58 - i * 6}" height="3" '
                      f'fill="{WHITE}" style="animation-delay:-{i * .11:.2f}s"/>' for i in range(4))
    # parked until the lights go out, then away; comes back round to the grid
    return (f'<g transform="translate(36,376)">'
            f'<animateTransform attributeName="transform" type="translate" dur="8s" repeatCount="indefinite" '
            f'values="36 376;36 376;1060 376;-280 376;36 376" keyTimes="0;0.43;0.64;0.6401;1" '
            f'calcMode="spline" keySplines="0 0 1 1;0.6 0 0.9 0.6;0 0 1 1;0.1 0.7 0.3 1"/>'
            f'{streaks}{embed(car_body(), 0, 0, 3)}{wheel(42, 56)}{wheel(180, 56)}</g>')


def start_lights():
    """Five red lights come on one by one, then all go out together."""
    out = [f'<rect x="38" y="30" width="170" height="36" rx="8" fill="{BLACK}"/>']
    for i in range(5):
        cx, on = 59 + i * 32, (0.5 + i * 0.5) / 8
        out.append(f'<circle cx="{cx}" cy="48" r="11" fill="#3a0a08"/>'
                   f'<circle cx="{cx}" cy="48" r="11" fill="#ff1e12" stroke="#ff8a80" stroke-width="2" opacity="0">'
                   f'<animate attributeName="opacity" calcMode="discrete" values="0;1;0" '
                   f'keyTimes="0;{on:.4f};0.43" dur="8s" repeatCount="indefinite"/></circle>')
    out.append(f'<text x="224" y="54" class="mono" font-size="16" font-weight="bold" font-style="italic" fill="{WHITE}" opacity="0">'
               f'LIGHTS OUT AND SHIP IT!<animate attributeName="opacity" calcMode="discrete" values="0;1;0" '
               f'keyTimes="0;0.43;0.8" dur="8s" repeatCount="indefinite"/></text>')
    return "".join(out)


def kerb(y):
    blocks = "".join(f'<rect x="{x}" y="{y}" width="40" height="14" fill="{RED}"/>'
                     f'<rect x="{x + 40}" y="{y}" width="40" height="14" fill="{WHITE}"/>'
                     for x in range(0, W + 160, 80))
    return f'<g class="kerb">{blocks}</g>'


def flag(x, y, cell=11):
    """Waving chequered flag."""
    out = [f'<rect x="{x - 5}" y="{y - 6}" width="4" height="{cell * 5 + 34}" fill="{BLACK}"/>']
    for col in range(7):
        squares = "".join(f'<rect x="{x + col * cell}" y="{y + row * cell}" width="{cell}" height="{cell}" '
                          f'fill="{BLACK if (row + col) % 2 else WHITE}"/>' for row in range(5))
        out.append(f'<g class="wave" style="animation-delay:-{(6 - col) * .17:.2f}s">{squares}</g>')
    return "".join(out)


def character():
    c = CELL
    lines = "".join(f'<path d="M{AX + 195} {AY + 150}L{AX + 195 + dx} {AY + 150 + dy}"/>'
                    for dx, dy in ((-190, -150), (-120, -150), (-40, -150), (60, -150), (150, -150), (200, -100),
                                   (200, -20), (200, 80), (-200, 90), (-200, 0), (-200, -80)))
    out = [f'<g stroke="#d0d0d0" stroke-width="2" stroke-dasharray="60 30" class="burst">{lines}</g>',
           f'<circle cx="{AX + 65 * c}" cy="{AY + 45 * c}" r="118" fill="{WHITE}"/>',
           '<g class="bob">', embed(coder(), AX, AY, c)]
    lids = "".join(f'<rect x="{AX + x * c}" y="{AY + 39 * c}" width="{10 * c}" height="{10 * c}" fill="rgb{P}"/>'
                   f'<rect x="{AX + x * c}" y="{AY + 45 * c}" width="{10 * c}" height="{c}" fill="{BLACK}"/>'
                   for x in (52, 69))
    out.append(f'<g opacity="0">{lids}<animate attributeName="opacity" calcMode="discrete" values="0;1;0" '
               f'keyTimes="0;0.94;0.98" dur="4s" repeatCount="indefinite"/></g></g>')
    out.append(f'<g class="tap">{embed(hand(False), AX + 22 * c, AY + 97 * c, c)}</g>')
    out.append(f'<g class="tap" style="animation-delay:-.17s">{embed(hand(True), AX + 88 * c, AY + 97 * c, c)}</g>')
    for i, x in enumerate((115, 119)):
        out.append(f'<path class="steam" style="animation-delay:-{i}s" d="M{AX + x * c} {AY + 94 * c}q-6 -7 0 -14t0 -14" '
                   f'fill="none" stroke="#9a9a9a" stroke-width="3"/>')
    # floating code windows
    for wx, wy, delay in ((AX + 30, AY + 40, 0), (AX + 292, AY + 128, 1.2)):
        bars = "".join(f'<rect class="code" x="{wx + 8 + indent}" y="{wy + 20 + i * 9}" width="{width}" height="4" '
                       f'fill="{RED if i == 1 else "#dddddd"}" style="animation-delay:-{delay + i * .4:.1f}s"/>'
                       for i, (indent, width) in enumerate(((0, 42), (8, 50), (16, 34), (8, 46), (0, 22))))
        out.append(f'<g class="float" style="animation-delay:-{delay}s"><rect x="{wx}" y="{wy}" width="78" height="70" rx="5" '
                   f'fill="{BLACK}"/><circle cx="{wx + 9}" cy="{wy + 9}" r="3" fill="{RED}"/>'
                   f'<circle cx="{wx + 19}" cy="{wy + 9}" r="3" fill="{WHITE}"/>{bars}</g>')
    return "".join(out)


def word(text, x0, y0, cell, delay):
    out = []
    for i, letter in enumerate(text):
        face, shadow = [], []
        for r, line in enumerate(FONT[letter]):
            for c, bit in enumerate(line):
                if bit == "1":
                    x, y = x0 + (i * 6 + c) * cell, y0 + r * cell
                    shadow.append(f'<rect x="{x + 4:g}" y="{y + 4:g}" width="{cell:g}" height="{cell:g}"/>')
                    face.append(f'<rect x="{x:g}" y="{y:g}" width="{cell - .6:g}" height="{cell - .6:g}"/>')
        out.append(f'<g class="letter" style="animation-delay:{delay + i * .07:.2f}s">'
                   f'<g fill="{BLACK}">{"".join(shadow)}</g><g fill="{WHITE}">{"".join(face)}</g></g>')
    return "".join(out)


def typing(x, y):
    """Lines typed one after another, looping."""
    each, char = 4.0, 10.8
    total = each * len(ROLES)
    out = []
    for i, text in enumerate(ROLES):
        width = len(text) * char
        begin, typed, end = i * each, i * each + 1.6, (i + 1) * each
        times = [0, begin, typed, end - .01]
        values = [0, 0, width, width]
        if i == 0:
            times, values = times[1:], values[1:]
        times += [end, total] if end < total else [total]
        values += [0, 0] if end < total else [0]
        key_times = ";".join(f"{t / total:.4f}" for t in times)
        widths = ";".join(f"{v:g}" for v in values)
        out.append(
            f'<clipPath id="t{i}"><rect x="{x}" y="{y - 20}" height="28" width="0">'
            f'<animate attributeName="width" values="{widths}" keyTimes="{key_times}" '
            f'dur="{total}s" repeatCount="indefinite"/></rect></clipPath>'
            f'<text x="{x}" y="{y}" class="mono" font-size="18" font-weight="bold" fill="{WHITE}" textLength="{width:g}" '
            f'clip-path="url(#t{i})">{text.replace("&", "&amp;")}</text>')
    return "".join(out)


def build():
    dashes = "".join(f'<rect x="{x}" y="440" width="50" height="5" fill="{WHITE}"/>' for x in range(0, W + 200, 100))
    stripes = "".join(f'<path d="M{x} 366L{x + 60} 15h26L{x + 26} 366z"/>' for x in (330, 400, 470))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>
.mono{{font-family:ui-monospace,SFMono-Regular,Consolas,Menlo,monospace}}
.letter{{animation:drive .45s ease-out both}}
.kerb{{animation:kerb .45s linear infinite}}
.road{{animation:road .3s linear infinite}}
.streak{{animation:streak .45s linear infinite}}
.wave{{animation:wave 1.2s ease-in-out infinite}}
.bob{{animation:bob 3.2s ease-in-out infinite}}
.tap{{animation:tap .34s steps(1) infinite}}
.steam{{animation:steam 2s ease-out infinite}}
.float{{animation:float 3s ease-in-out infinite}}
.code{{animation:code 2.4s steps(8) infinite;transform-box:fill-box;transform-origin:left}}
.burst{{animation:burst 1s linear infinite}}
.ping{{animation:ping 1.5s ease-out infinite;transform-box:fill-box;transform-origin:center}}
@keyframes drive{{from{{opacity:0;transform:translateX(-60px) skewX(-18deg)}}to{{opacity:1;transform:none}}}}
@keyframes kerb{{to{{transform:translateX(-80px)}}}}
@keyframes road{{to{{transform:translateX(-100px)}}}}
@keyframes streak{{0%{{opacity:0;transform:translateX(26px)}}50%{{opacity:.9}}100%{{opacity:0;transform:translateX(-26px)}}}}
@keyframes wave{{50%{{transform:translateY(7px)}}}}
@keyframes bob{{50%{{transform:translateY(-3px)}}}}
@keyframes tap{{50%{{transform:translateY(-4px)}}}}
@keyframes steam{{0%{{opacity:0;transform:translateY(6px)}}40%{{opacity:1}}100%{{opacity:0;transform:translateY(-12px)}}}}
@keyframes float{{50%{{transform:translateY(-9px)}}}}
@keyframes code{{0%{{transform:scaleX(0)}}60%,100%{{transform:scaleX(1)}}}}
@keyframes burst{{to{{stroke-dashoffset:-90}}}}
@keyframes ping{{0%{{opacity:.8;transform:scale(1)}}100%{{opacity:0;transform:scale(2.8)}}}}
</style>
<defs><clipPath id="card"><rect width="{W}" height="{H}" rx="14"/></clipPath>
<clipPath id="art"><rect x="590" y="14" width="410" height="352"/></clipPath></defs>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="{WHITE}"/>
<g clip-path="url(#art)">{character()}</g>
<path d="M0 14H640L590 366H0z" fill="{RED}"/>
<g fill="{DARK_RED}" opacity=".45">{stripes}</g>
<path d="M640 14L590 366h12L652 14z" fill="{BLACK}"/>
{flag(522, 262)}
{start_lights()}
{word("KARTHIKEYA", 40, 92, 8.6, .1)}
{word("KOMPELLA", 40, 166, 8.6, .7)}
{typing(40, 262)}
<text x="40" y="292" class="mono" font-size="14" fill="{WHITE}">Python · FastAPI · PostgreSQL · LangGraph · AWS</text>
<rect x="40" y="312" width="196" height="36" rx="18" fill="{WHITE}"/>
<circle class="ping" cx="62" cy="330" r="6" fill="{RED}"/><circle cx="62" cy="330" r="6" fill="{RED}"/>
<text x="78" y="336" class="mono" font-size="16" font-weight="bold" fill="{BLACK}"><tspan fill="{RED}">LIVE</tspan> knetra.live</text>
<rect x="0" y="366" width="{W}" height="100" fill="#1c1c1c"/>
<rect x="0" y="366" width="{W}" height="4" fill="{WHITE}"/>
<g class="road">{dashes}</g>
{car()}
{kerb(0)}
{kerb(466)}
</g>
</svg>
"""


if __name__ == "__main__":
    target = Path(__file__).parent / "assets" / "banner.svg"
    target.parent.mkdir(exist_ok=True)
    target.write_text(build(), encoding="utf-8")
    print(target, target.stat().st_size, "bytes")
