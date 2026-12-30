"""Piezas comunes de las figuras. Solo biblioteca estándar."""
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
GRIS, AZUL, ROJO, VERDE, TINTA, SUAVE, REJA = '#8a8984', '#2a78d6', '#e34948', '#1f8a5b', '#1c1c1f', '#5c5c63', '#e6e4de'


def datos():
    with open(os.path.join(AQUI, 'datos.json'), encoding='utf-8') as f:
        return json.load(f)


def cab(w, h):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="system-ui, Segoe UI, Roboto, Arial, sans-serif">\n'
         f'<rect width="{w}" height="{h}" fill="#fff"/>\n<defs>')
    for n, c in (('f', SUAVE), ('fr', ROJO), ('fa', AZUL)):
        s += (f'<marker id="{n}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
              f'<path d="M0 0L10 5L0 10z" fill="{c}"/></marker>')
    return s + '</defs>\n'


def num(v, d=0):
    return f'{v:,.{d}f}'.replace(',', '_').replace('.', ',').replace('_', '.')


def texto(x, y, s, tam=14, color=TINTA, ancla='start', peso=400):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{tam}" fill="{color}" text-anchor="{ancla}" font-weight="{peso}">{s}</text>\n'


def linea(x1, y1, x2, y2, c=SUAVE, g=1.5, extra=''):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{g}" {extra}/>\n'


def poli(pts, c, g=2.5, extra=''):
    return '<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="none" stroke="{c}" stroke-width="{g}" stroke-linejoin="round" {extra}/>\n'


def punto(x, y, c, r=5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"/>\n'


def caja(x, y, w, h, relleno='#e7f0fa', borde=AZUL, g=1.5):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{relleno}" stroke="{borde}" stroke-width="{g}"/>\n'


def ejes(X, Y, xs, ys, fx, fy, tx, ty, x0, x1, y0, y1):
    s = ''
    for v in ys:
        s += linea(x0, Y(v), x1, Y(v), REJA, 1) + texto(x0 - 8, Y(v) + 4, fy(v), 12, SUAVE, 'end')
    for v in xs:
        s += texto(X(v), y0 + 18, fx(v), 12, SUAVE, 'middle')
    return s + linea(x0, y0, x1, y0, SUAVE, 1) + texto((x0 + x1) / 2, y0 + 38, tx, 13, SUAVE, 'middle') + texto(x0 - 46, y1 - 14, ty, 13, SUAVE)


def guarda(nombre, s):
    with open(os.path.join(AQUI, nombre + '.svg'), 'w', encoding='utf-8') as f:
        f.write(s + '</svg>\n')


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>\n'


def parrafo(x, y, lineas, tam=13, color=TINTA, ancla='start', peso=400, salto=18):
    return ''.join(texto(x, y + i * salto, l, tam, color, ancla, peso) for i, l in enumerate(lineas))


def trazo(d, c=SUAVE, g=2, extra='marker-end="url(#f)"'):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{g}" {extra}/>\n'
