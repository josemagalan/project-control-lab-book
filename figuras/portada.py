"""Portada vectorial de «Control integrado de proyectos a la vista» y adaptación horizontal.

Uso: python3 figuras/portada.py
Solo biblioteca estándar. Los SVG se escriben junto a este archivo.
Misma composición que las portadas de «Evolución a la vista» y «Proyectos a la vista», con el terracota como color
principal. Las cifras del panel son las del ejemplo «Reforma de una oficina» en la semana 7 (ver portada.md).
Contenido: CC BY 4.0; código: MIT (licencias del repositorio).
"""
from html import escape
from pathlib import Path

from comun import datos

INK = "#2b1a14"
MUTED = "#6e5f59"
TERRA = "#b4472a"
BLUE = "#1f63b0"
GREY = "#8f8782"
PALE_TERRA = "#f7e7e0"
PAPER = "#f7f5f2"
LINE = "#e0d7d2"
REJA = "#eee8e4"

# Título y subtítulo: se cambian aquí.
TITULO = ("Control integrado", "de proyectos a la vista.")
SUBTITULO = ("Valor ganado, programación", "ganada y duración ganada")
LEMA = "Mide. Interpreta. Decide."
TITLE = "Control integrado de proyectos a la vista. Valor ganado, programación ganada y duración ganada en un laboratorio interactivo"
AUTHORS = ["José Manuel Galán", "Silvia Díaz-de la Fuente", "Virginia Ahedo", "María Pereda", "José Ignacio Santos"]

# «Reforma de una oficina»: (actividad, inicio, duración, presupuesto, avance en la semana 7).
AT = 7
ACTS = [("A", 0, 2, 4000, 1), ("B", 2, 1, 2000, 1), ("C", 3, 3, 9000, .75), ("D", 3, 4, 6000, .6),
        ("E", 7, 2, 5000, 0), ("F", 9, 1, 4000, 0)]
SERIE = [{"t": 0, "PV": 0, "EV": 0, "AC": 0}] + datos()["late"]
BAC = sum(a[3] for a in ACTS)
PLAZO = max(a[1] + a[2] for a in ACTS)
HOY = SERIE[AT]


def programacion_ganada():
    """Semana en la que el plan preveía el EV de hoy."""
    c = max(i for i in range(AT + 1) if SERIE[i]["PV"] <= HOY["EV"])
    a, b = SERIE[c]["PV"], SERIE[c + 1]["PV"]
    return c + (HOY["EV"] - a) / (b - a)


ES = programacion_ganada()
FIN_PLAN, FIN_RITMO = HOY["plan"], HOY["ritmo"]
assert BAC == 30000 and PLAZO == 10
assert abs(sum(b * p for _, _, _, b, p in ACTS) - HOY["EV"]) < 1e-6
assert abs(ES - 5.3) < 1e-9
assert abs(FIN_PLAN - (PLAZO + AT - ES)) < 1e-9 and abs(FIN_RITMO - PLAZO * AT / ES) < 1e-9


def n1(v):
    return f"{v:.1f}".replace(".", ",")


def text(x, y, value, size=24, fill=INK, weight=400, extra=""):
    return f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{fill}" font-weight="{weight}" {extra}>{escape(str(value))}</text>'


def rect(x, y, w, h, fill, radius=0, stroke="none", sw=1, extra=""):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def line(x1, y1, x2, y2, color=LINE, width=2, extra=""):
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{color}" stroke-width="{width}" {extra}/>'


def path(d, color, width=2, fill="none", extra=""):
    return f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def circle(cx, cy, r, fill, stroke="none", sw=1):
    return f'<circle cx="{cx:g}" cy="{cy:g}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def label(x, y, value, fill=MUTED, size=17):
    return text(x, y, value, size, fill, 600, 'letter-spacing="2"')


def flecha(x1, y1, x2, y2, color, width=2.5):
    """Segmento con punta de flecha en (x2, y2)."""
    dx, dy = x2 - x1, y2 - y1
    n = (dx * dx + dy * dy) ** 0.5
    ux, uy = dx / n, dy / n
    bx, by = x2 - 11 * ux, y2 - 11 * uy
    px, py = -uy * 5.5, ux * 5.5
    return (line(round(x1, 1), round(y1, 1), round(bx, 1), round(by, 1), color, width)
            + f'<path d="M {x2:.1f} {y2:.1f} L {bx + px:.1f} {by + py:.1f} L {bx - px:.1f} {by - py:.1f} Z" fill="{color}"/>')


def avance(x, y):
    """01 / MIDE: el avance de cada actividad en la semana 7."""
    out = [label(x, y, "ACT.", MUTED, 12), label(x + 58, y, "AVANCE", MUTED, 12)]
    for i, (a, _, _, _, p) in enumerate(ACTS):
        yy = y + 24 + i * 40
        out.append(rect(x, yy, 36, 30, BLUE if p == 1 else TERRA if p else "#ffffff", 6, GREY if not p else "none", 1.5))
        out.append(text(x + 18, yy + 22, a, 19, "#ffffff" if p else MUTED, 700, 'text-anchor="middle"'))
        out.append(rect(x + 58, yy + 9, 76, 12, "#e8dfda", 6))
        if p:
            out.append(rect(x + 58, yy + 9, 76 * p, 12, BLUE, 6))
        out.append(text(x + 193, yy + 21, f"{p * 100:.0f} %", 16, INK if p else MUTED, 500, 'text-anchor="end"'))
    return "".join(out)


def curvas(x0, y0, w, h):
    """02 / INTERPRETA: plan, valor ganado y coste hasta la semana 7."""
    X = lambda t: x0 + t / PLAZO * w
    Y = lambda v: y0 - v / BAC * h
    serie = lambda k, n: path("M " + " L ".join(f"{X(d['t']):.1f} {Y(d[k]):.1f}" for d in SERIE[:n + 1]),
                              {"PV": GREY, "EV": BLUE, "AC": TERRA}[k], 4)
    out = [line(x0, Y(BAC * k / 3), x0 + w, Y(BAC * k / 3), REJA, 1.5) for k in (1, 2, 3)]
    out += [line(x0, y0, x0 + w, y0, MUTED, 1.5)]
    for t in range(0, PLAZO + 1):
        out.append(line(X(t), y0, X(t), y0 + 5, MUTED, 1.2))
    out.append(line(X(AT), y0, X(AT), Y(BAC) + 4, INK, 2, 'stroke-dasharray="6 5"'))
    out.append(text(X(AT) + 10, y0 - 12, "semana 7", 17, INK, 600))
    out += [serie("PV", PLAZO), serie("AC", AT), serie("EV", AT)]
    # Retraso: del valor ganado de hoy, hacia atrás hasta el plan.
    y = Y(HOY["EV"])
    out.append(flecha(X(AT) - 9, y, X(ES) + 2, y, INK, 2.5))
    out.append(line(X(ES), y + 6, X(ES), y0, INK, 1.5, 'stroke-dasharray="3 5"'))
    out.append(circle(X(AT), Y(HOY["AC"]), 7, TERRA))
    out.append(circle(X(AT), y, 7, BLUE))
    out.append(text(X(AT) + 16, Y(HOY["AC"]) - 1, "Coste", 19, TERRA, 700))
    out.append(text(X(AT) + 16, y + 16, "Valor ganado", 19, BLUE, 700))
    out.append(text(X(9) - 4, Y(26000) - 14, "Plan", 19, MUTED, 700, 'text-anchor="end"'))
    out.append(text(X(ES) - 14, y - 26, f"{n1(AT - ES)} semanas", 20, INK, 700, 'text-anchor="end"'))
    out.append(text(X(ES) - 14, y - 4, "de retraso", 17, INK, 500, 'text-anchor="end"'))
    return "".join(out)


def final(x, y):
    """03 / DECIDE: cuándo acabará, según lo que se suponga del trabajo pendiente."""
    out = [text(x, y, "¿En qué semana acabará?", 22, INK, 500)]
    tope = 16
    e = 256 / tope
    for t in (0, 5, 10):
        out.append(line(x + t * e, y + 23, x + t * e, y + 134, REJA, 1))
    for i, (nombre, fin, color) in enumerate((("plan", PLAZO, GREY), ("sin más retraso", FIN_PLAN, BLUE),
                                              ("al mismo ritmo", FIN_RITMO, TERRA))):
        yy = y + 32 + i * 34
        out.append(rect(x, yy, round(fin * e, 1), 25, color, 4))
        out.append(text(x + 9, yy + 18, nombre, 15, "#ffffff", 600))
        out.append(text(round(x + fin * e + 7, 1), yy + 19, f"{fin:g}" if fin == PLAZO else n1(fin), 17, INK, 600))
    out.append(line(x, y + 134, x + 256, y + 134, LINE, 1.5))
    return "".join(out)


def actuar(x, y):
    """03 / DECIDE: la red, con la actividad en curso que mueve la entrega."""
    out = [text(x, y, "¿Dónde actuar?", 22, INK, 500)]
    pos = {"A": (18, 84), "B": (80, 84), "C": (142, 48), "D": (142, 120), "E": (204, 84), "F": (266, 84)}
    out.append(circle(x + pos["D"][0], y + pos["D"][1], 25, PALE_TERRA))
    for a, b in (("A", "B"), ("B", "C"), ("B", "D"), ("C", "E"), ("D", "E"), ("E", "F")):
        (x1, y1), (x2, y2) = pos[a], pos[b]
        n = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
        ux, uy = (x2 - x1) / n, (y2 - y1) / n
        crit = "C" not in (a, b)
        out.append(flecha(x + x1 + ux * 18, y + y1 + uy * 18, x + x2 - ux * 19, y + y2 - uy * 19, TERRA if crit else "#c9beb8", 3 if crit else 2))
    for a, (cx, cy) in pos.items():
        lleno = a == "D"
        out.append(circle(x + cx, y + cy, 17, TERRA if lleno else "#ffffff", GREY if a == "C" else TERRA, 2.5))
        out.append(text(x + cx, y + cy + 6.5, a, 18, "#ffffff" if lleno else MUTED if a == "C" else TERRA, 700, 'text-anchor="middle"'))
    return "".join(out)


def panel():
    """Laboratorio esquemático; coordenadas locales de 1020 × 730."""
    return "".join([
        rect(6, 12, 1020, 730, "#eae3de", 25),
        rect(0, 0, 1020, 730, "#ffffff", 25, LINE, 2),
        path("M 25 0 H 995 Q 1020 0 1020 25 V 72 H 0 V 25 Q 0 0 25 0", INK, 0, INK),
        circle(35, 36, 5, "#eab09c"),
        label(56, 42, "LABORATORIO / CONTROL DE PROYECTOS", "#ffffff", 16),
        # Pequeña marca: las tres barras del portal.
        rect(944, 37, 9, 12, "#a9c4e6", 2), rect(958, 30, 9, 19, "#eab09c", 2), rect(972, 22, 9, 27, "#ffffff", 2),
        rect(20, 92, 244, 616, "#faf4f1", 14),
        label(43, 130, "01 / MIDE", TERRA, 16),
        avance(43, 175),
        rect(43, 493, 193, 58, TERRA, 9),
        path("M 63 511 L 63 533 L 80 522 Z", "none", 0, "#ffffff"),
        text(98, 531, "Calcula", 24, "#ffffff", 600),
        circle(77, 624, 20, "none", MUTED, 2),
        text(77, 632, "?", 22, MUTED, 600, 'text-anchor="middle"'),
        text(110, 631, "¿Cómo va?", 21, MUTED),
        label(302, 130, "02 / INTERPRETA", BLUE, 16),
        text(302, 172, "Alcance, plazo y coste, a la vez", 30, INK, 600),
        curvas(302, 424, 673, 224),
        line(302, 449, 975, 449, LINE, 1.5),
        label(302, 488, "03 / DECIDE", TERRA, 16),
        final(302, 533),
        actuar(672, 533),
    ])


def svg_document(width, height, body, description):
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="cover-title cover-desc">
<title id="cover-title">{escape(TITLE)}</title>
<desc id="cover-desc">{escape(description)}</desc>
<metadata>Ilustración editorial original, adaptada de la portada de «Proyectos a la vista» con asistencia de Claude, 2026-12-30. Contenido CC BY 4.0. Texto editable; fuentes de sistema.</metadata>
<g font-family="Arial, Helvetica, sans-serif">{body}</g>
</svg>
'''


DESC = ("Panel de laboratorio con el avance de seis actividades en la semana 7, las curvas del plan, del valor ganado y "
        "del coste con 1,7 semanas de retraso, tres fechas de final y la red con la actividad que mueve la entrega.")


def portrait():
    return svg_document(1200, 1800, "".join([
        rect(0, 0, 1200, 1800, PAPER),
        rect(0, 0, 16, 1800, TERRA),
        label(90, 99, "ALCANCE · PLAZO · COSTE", TERRA, 19),
        line(90, 134, 1110, 134, LINE, 2),
        text(84, 262, TITULO[0], 124, INK, 700, 'letter-spacing="-5"'),
        text(86, 374, TITULO[1], 88, INK, 700, 'letter-spacing="-3"'),
        text(90, 474, SUBTITULO[0], 56, TERRA, 600, 'letter-spacing="-1.5"'),
        text(90, 536, SUBTITULO[1], 56, TERRA, 600, 'letter-spacing="-1.5"'),
        text(90, 594, "en un laboratorio interactivo", 41, INK, 400, 'letter-spacing="-0.5"'),
        '<g transform="translate(90 660)">' + panel() + '</g>',
        line(90, 1457, 150, 1457, TERRA, 3),
        text(173, 1467, LEMA, 34, INK, 500),
        line(90, 1545, 1110, 1545, LINE, 2),
        label(90, 1597, "AUTORES", MUTED, 16),
        text(90, 1648, " · ".join(AUTHORS[:2]), 30, INK, 500),
        text(90, 1694, " · ".join(AUTHORS[2:]), 30, INK, 500),
        label(90, 1760, "PROJECT CONTROL LAB · EVM · ES · EDM", TERRA, 16),
        rect(1005, 1735, 28, 28, TERRA, 5), rect(1043, 1735, 28, 28, BLUE, 5), rect(1081, 1735, 28, 28, "#f0d3c8", 5),
    ]), "Portada con el título completo y los cinco autores. " + DESC)


def landscape():
    return svg_document(1800, 1000, "".join([
        rect(0, 0, 1800, 1000, PAPER),
        rect(0, 0, 16, 1000, TERRA),
        label(80, 96, "ALCANCE · PLAZO · COSTE", TERRA, 17),
        text(76, 230, TITULO[0], 76, INK, 700, 'letter-spacing="-3"'),
        text(77, 306, TITULO[1], 54, INK, 700, 'letter-spacing="-1.8"'),
        text(80, 414, SUBTITULO[0], 44, TERRA, 600, 'letter-spacing="-1.2"'),
        text(80, 464, SUBTITULO[1], 44, TERRA, 600, 'letter-spacing="-1.2"'),
        text(80, 520, "en un laboratorio interactivo", 36, INK),
        line(80, 624, 126, 624, TERRA, 3),
        text(149, 634, LEMA, 26, INK, 500),
        '<g transform="translate(745 178) scale(0.94)">' + panel() + '</g>',
        line(80, 748, 650, 748, LINE, 2),
        text(80, 798, AUTHORS[0], 25, INK, 500),
        text(80, 837, AUTHORS[1], 25, INK, 500),
        text(80, 876, AUTHORS[2] + " · " + AUTHORS[3], 25, INK, 500),
        text(80, 915, AUTHORS[4], 25, INK, 500),
        label(745, 96, "PROJECT CONTROL LAB · EVM · ES · EDM", TERRA, 16),
    ]), "Adaptación horizontal: título y autores a la izquierda. " + DESC)


if __name__ == "__main__":
    for nombre, contenido in (("portada.svg", portrait()), ("portada-horizontal.svg", landscape())):
        destino = Path(__file__).resolve().parent / nombre
        destino.write_text(contenido, encoding="utf-8", newline="\n")
        print(destino)
