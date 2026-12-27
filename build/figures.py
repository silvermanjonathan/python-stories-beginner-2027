"""The drawings for the math questions, as SVG. Colors come from the page's own style."""
INK, TEAL, CLAY, PAPER = "#17181B", "#0E4D52", "#9C2B22", "#FFFDF7"


def text(x, y, t, color=INK, size=20, anchor="middle"):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="700" text-anchor="{anchor}" font-family="DM Sans,system-ui,sans-serif">{t}</text>'


def line(x1, y1, x2, y2, color=INK, w=3, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}" {extra}/>'


def svg(w, h, label, body):
    return f'<svg class="fig" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">{body}</svg>'


def over_600():
    at = lambda n: 60 + (n - 590) * 24
    b = line(30, 70, 590, 70)
    for n in range(590, 611):
        b += line(at(n), 62, at(n), 78, w=2)
    for n in (590, 595, 600, 605, 610):
        b += text(at(n), 106, n)
    b += line(at(600), 70, 590, 70, TEAL, 8) + f'<path d="M580 56 L604 70 L580 84 Z" fill="{TEAL}"/>'
    b += f'<circle cx="{at(600)}" cy="70" r="10" fill="{PAPER}" stroke="{TEAL}" stroke-width="4"/>'
    return svg(620, 120, "Number line from 590 to 610 with an open circle at 600 and an arrow to the right", b + text(at(600) + 10, 34, "more than 600", TEAL, 20, "start"))


def minus_6():
    at = lambda n: 310 + n * 34
    b = line(40, 70, 580, 70)
    for n in range(-7, 8):
        b += line(at(n), 62, at(n), 78, w=2) + text(at(n), 106, str(n).replace("-", "\u2212"), size=18)
    b += f'<circle cx="{at(-6)}" cy="70" r="9" fill="{CLAY}"/>' + line(at(-6), 40, at(0), 40, CLAY, 4)
    b += line(at(-6), 30, at(-6), 50, CLAY, 4) + line(at(0), 30, at(0), 50, CLAY, 4)
    return svg(620, 120, "Number line from minus 7 to 7 with a dot at minus 6 and a bar from minus 6 to 0", b + text(at(-3), 26, "how far?", CLAY))


def triangle():
    # 5 pixels here for each pixel in the game: bumper center (150, 250), ball center (180, 210)
    bx, by, k = 200, 270, 5
    x, y = bx + 30 * k, by - 40 * k
    b = f'<circle cx="{bx}" cy="{by}" r="{30 * k}" fill="#FFE0A3" stroke="#8A5A00" stroke-width="3"/>'
    b += f'<circle cx="{x}" cy="{y}" r="{10 * k}" fill="#D9D9D9" stroke="{INK}" stroke-width="3"/>'
    b += line(bx, by, x, by, INK, 4) + line(x, by, x, y, INK, 4) + line(bx, by, x, y, CLAY, 4, 'stroke-dasharray="10 7"')
    b += f'<path d="M{x - 18} {by} V{by - 18} H{x}" fill="none" stroke="{INK}" stroke-width="3"/>'
    b += text((bx + x) / 2, by + 28, "30") + text(x + 14, (by + y) / 2 + 24, "40", anchor="start") + text(bx + 48, (by + y) / 2 + 6, "how long?", CLAY, anchor="end")
    b += text(bx, by + 60, "bumper (150, 250)") + text(x + 60, y + 6, "ball (180, 210)", anchor="start")
    return svg(620, 430, "A triangle between the center of a bumper and the center of a ball, 30 across and 40 up", b)


FIGURES = dict(over600=over_600(), minus6=minus_6(), triangle=triangle())
