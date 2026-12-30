"""Figuras del capítulo 7. Uso: python3 07-figuras.py (simulación con semilla fija)."""
import random
from comun import *

s = cab(760, 300)
def act(x, y, t, d, n, crit):
    c = ROJO if crit else GRIS
    return caja(x, y, 170, 74, '#fdecec' if crit else '#f3f2ee', c, 2.5 if crit else 1.5) + texto(x + 85, y + 24, t, 15, ancla='middle', peso=700) + texto(x + 85, y + 43, d, 12.5, SUAVE, 'middle') + texto(x + 85, y + 62, n, 12.5, ROJO if 'tarde' in n else (VERDE if 'antes' in n else SUAVE), 'middle', 600)
s += act(20, 24, 'Cimentación', '3 semanas · 3.000 €', '2 semanas tarde', True) + act(270, 24, 'Estructura', '4 semanas · 6.000 €', 'tiene que esperar', True) + act(560, 74, 'Montaje', '2 semanas · 4.000 €', 'tiene que esperar', True) + act(145, 134, 'Fabricación', '5 semanas · 15.000 €', '1 semana antes', False)
s += linea(192, 61, 267, 61, ROJO, 3, 'marker-end="url(#fr)"') + linea(442, 61, 557, 100, ROJO, 3, 'marker-end="url(#fr)"') + linea(317, 171, 557, 126, GRIS, 2, 'marker-end="url(#f)"')
s += caja(20, 232, 350, 48, '#e6f4ec', VERDE) + texto(195, 262, 'Semana 4: SPI(t) = 1,05, parece adelantado', 14.5, ancla='middle', peso=600)
s += caja(390, 232, 350, 48, '#fdecec', ROJO) + texto(565, 262, 'Acabará en la semana 11, no en la 9', 14.5, ancla='middle', peso=600)
guarda('07-red', s)

d = datos(); pv = d['early']; DUR = {'A': (3, 3000), 'B': (4, 6000), 'C': (5, 15000), 'D': (2, 4000)}
def es_de(ev):
    for i in range(9):
        if ev < pv[i + 1] - 1e-9:
            return i + (ev - pv[i]) / (pv[i + 1] - pv[i])
    return 9.0
rnd = random.Random(7); M = 5000; col = {t: [] for t in range(1, 10)}
for _ in range(M):
    r = {k: v[0] * rnd.triangular(.85, 1.4, 1) for k, v in DUR.items()}
    ini = {'A': 0, 'C': 0, 'B': r['A']}; ini['D'] = max(r['A'] + r['B'], r['C'])
    for t in col:
        ev = sum(DUR[k][1] * min(1, max(0, (t - ini[k]) / r[k])) for k in DUR)
        col[t].append(es_de(ev) / t)
q = {t: (sorted(v)[M // 10], sorted(v)[M * 9 // 10]) for t, v in col.items()}
x0, x1, y0, y1 = 80, 590, 300, 40
X = lambda t: x0 + (x1 - x0) * (t - 1) / 8
Y = lambda v: y0 - (y0 - y1) * (v - .6) / .55
s = cab(760, 360) + ejes(X, Y, range(1, 10), (.6, .7, .8, .9, 1, 1.1), str, lambda v: num(v, 1), 'Semana', 'SPI(t)', x0, x1, y0, y1)
s += '<polygon points="' + ' '.join(f'{X(t):.1f},{Y(q[t][1]):.1f}' for t in q) + ' ' + ' '.join(f'{X(t):.1f},{Y(q[t][0]):.1f}' for t in reversed(q)) + '" fill="#d9e8f8"/>\n'
s += linea(x0, Y(1), x1, Y(1), SUAVE, 1)
s += poli([(X(r['t']), Y(r['SPIt'])) for r in d['nave'][:9]], ROJO, 3)
s += texto(x1 + 10, Y(sum(q[9]) / 2) + 5, 'Lo esperable', 14, AZUL, peso=600) + texto(x1 + 10, Y(d['nave'][8]['SPIt']) + 5, 'La nave', 14, ROJO, peso=600)
guarda('07-banda', s)
print({t: (round(a, 2), round(b, 2), round(d['nave'][t - 1]['SPIt'], 2)) for t, (a, b) in q.items()})

# El colchón de Electrona: gastado frente a trabajo hecho.
x0, x1, y0, y1 = 80, 560, 330, 40
X = lambda v: x0 + (x1 - x0) * v / 100
Y = lambda v: y0 - (y0 - y1) * v / 100
s = cab(760, 390)
s += f'<polygon points="{X(0)},{Y(0)} {X(0)},{Y(100)} {X(100)},{Y(100)}" fill="#fdecec"/>\n<polygon points="{X(0)},{Y(0)} {X(100)},{Y(0)} {X(100)},{Y(100)}" fill="#e6f4ec"/>\n'
s += ejes(X, Y, range(0, 101, 25), range(0, 101, 25), lambda v: f'{v} %', lambda v: f'{v} %', 'Trabajo hecho', 'Colchón gastado', x0, x1, y0, y1)
s += linea(X(0), Y(0), X(100), Y(100), SUAVE, 1.5, 'stroke-dasharray="6 4"')
s += parrafo(X(4), Y(91), ('El colchón se gasta más', 'deprisa que se avanza'), 13.5, ROJO, peso=600) + parrafo(X(96), Y(16), ('Sobra colchón para', 'lo que queda'), 13.5, VERDE, 'end', 600)
pts = ((24, 33.3, 'día 4', -10, -8, 'end'), (32, 66.7, 'día 5', -10, -8, 'end'), (62, 66.7, 'día 10', 0, -14, 'middle'), (83, 66.7, 'día 14', 4, 24, 'middle'))
s += poli([(X(0), Y(0))] + [(X(a), Y(b)) for a, b, *_ in pts], TINTA, 2)
for a, b, t, dx, dy, an in pts:
    s += punto(X(a), Y(b), TINTA, 6) + texto(X(a) + dx, Y(b) + dy, t, 14, ancla=an, peso=700)
s += parrafo(580, 120, ('La misma altura,', '2 días de 3, es una', 'alarma el día 5', 'y una situación', 'cómoda el 14.'), 14, TINTA)
guarda('07-colchon', s)

# Trabajar en orden: hecho frente a lo previsto en ES. Esquema sin datos.
s = cab(760, 300); xe = 400
s += texto(xe, 24, 'momento ES', 14, AZUL, 'middle', 700) + linea(xe, 32, xe, 238, AZUL, 2.5)
s += texto(xe - 14, 48, 'el plan ya lo pedía', 13, SUAVE, 'end') + texto(xe + 14, 48, 'todavía no tocaba', 13, SUAVE)
for i, (a, b, h, t, c) in enumerate(((130, 340, 340, 'hecha', SUAVE), (240, 560, 310, 'falta trabajo que tocaba', ROJO), (280, 620, 510, 'trabajo adelantado', '#b8791b'))):
    y = 64 + i * 58
    s += texto(20, y + 24, 'Actividad ' + str(i + 1), 14, peso=700)
    s += rect(a, y, min(h, xe) - a, 36, '#9fc3ec')
    if h < xe and b > xe: s += rect(h, y, xe - h, 36, '#f3a9a8')
    if h > xe: s += rect(xe, y, h - xe, 36, '#e3b04b')
    s += f'<rect x="{a}" y="{y}" width="{b - a}" height="36" fill="none" stroke="{TINTA}" stroke-width="1.5"/>\n'
    s += linea(xe, y, xe, y + 36, AZUL, 2.5) + (texto(b + 10, y + 23, t, 13, c, peso=600) if i != 2 else texto(b + 10, y + 16, 'trabajo', 13, c, peso=600) + texto(b + 10, y + 32, 'adelantado', 13, c, peso=600))
for x, c, t in ((20, '#9fc3ec', 'hecho y tocaba: esto cuenta para P'), (300, '#f3a9a8', 'tocaba y falta'), (450, '#e3b04b', 'hecho antes de tiempo')):
    s += rect(x, 262, 16, 16, c) + texto(x + 23, 275, t, 13)
guarda('07-orden', s)
