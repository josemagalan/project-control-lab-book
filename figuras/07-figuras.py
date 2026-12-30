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
