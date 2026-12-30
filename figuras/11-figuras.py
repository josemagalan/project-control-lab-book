"""Figuras y cifras del capítulo 11. Uso: python3 11-figuras.py (simulación con semilla fija; un minuto).

Modelo inventado sobre la nave: duración de cada actividad = prevista · triangular(0,85; 1; 1,40);
coste = presupuesto · la misma desviación de la duración · triangular(0,95; 1; 1,05).
"""
import random
from comun import *

DUR = {'A': (3, 3000), 'B': (4, 6000), 'C': (5, 15000), 'D': (2, 4000)}
BAC, PD, N = 28000, 9, 40000
rnd = random.Random(11)
sims = []
for _ in range(N):
    f = {k: rnd.triangular(.85, 1.4, 1) for k in DUR}
    r = {k: DUR[k][0] * f[k] for k in DUR}
    c = {k: DUR[k][1] * f[k] * rnd.triangular(.95, 1.05, 1) for k in DUR}
    ini = {'A': 0, 'C': 0, 'B': r['A']}; ini['D'] = max(r['A'] + r['B'], r['C'])
    sims.append((f, r, c, ini, ini['D'] + r['D'], sum(c.values())))

def en(s, x):
    """Tiempo y coste en los que la ejecución s llega a la fracción x del trabajo."""
    _, r, c, ini, T, C = s
    lo, hi = 0.0, T
    ev = lambda t: sum(DUR[k][1] * min(1, max(0, (t - ini[k]) / r[k])) for k in DUR)
    for _ in range(24):
        m = (lo + hi) / 2
        if ev(m) < x * BAC: lo = m
        else: hi = m
    return hi, sum(c[k] * min(1, max(0, (hi - ini[k]) / r[k])) for k in DUR)

def pct(v, p):
    v = sorted(v); return v[min(len(v) - 1, int(p * len(v)))]
def rango(v, x): return sum(1 for a in v if a <= x) / len(v)

T = [s[4] for s in sims]; C = [s[5] for s in sims]
print('duración: media %.2f, P(<=9) %.3f, P(<=10) %.3f, P(<=11) %.3f, P50 %.2f, P80 %.2f, P90 %.2f' % (sum(T) / N, rango(T, 9), rango(T, 10), rango(T, 11), pct(T, .5), pct(T, .8), pct(T, .9)))
print('coste: media %.0f, P(<=28000) %.3f, P80 %.0f, P90 %.0f' % (sum(C) / N, rango(C, 28000), pct(C, .8), pct(C, .9)))
print('camino A-B-D largo:', sum(1 for s in sims if s[1]['A'] + s[1]['B'] >= s[1]['C']) / N)

# 1. Histograma de la duración
paso = .25; bins = {}
for t in T: bins[int(t / paso)] = bins.get(int(t / paso), 0) + 1
mx = max(bins.values()); x0, x1, y0, y1 = 70, 720, 270, 50
X = lambda t: x0 + (x1 - x0) * (t - 7.5) / 5; Y = lambda n: y0 - (y0 - y1) * n / mx
s = cab(760, 330)
for b, n in sorted(bins.items()):
    s += f'<rect x="{X(b * paso) + 1:.1f}" y="{Y(n):.1f}" width="{X(paso) - X(0) - 2:.1f}" height="{y0 - Y(n):.1f}" fill="{AZUL if b * paso < 9 else "#c9d6e6"}"/>\n'
s += linea(x0, y0, x1, y0, SUAVE, 1) + ''.join(texto(X(v), y0 + 18, num(v), 12, SUAVE, 'middle') for v in (8, 9, 10, 11, 12)) + texto((x0 + x1) / 2, y0 + 40, 'Duración del proyecto (semanas)', 13, SUAVE, 'middle')
s += linea(X(9), y0, X(9), 30, TINTA, 1.5, 'stroke-dasharray="4 4"') + texto(X(9) - 8, 40, 'Plan: 9 semanas', 14, ancla='end', peso=600)
p80 = pct(T, .8); s += linea(X(p80), y0, X(p80), 30, ROJO, 1.5, 'stroke-dasharray="4 4"') + texto(X(p80) + 8, 40, f'8 de cada 10 acaban antes de {num(p80, 1)}', 14, ROJO, peso=600)
guarda('11-duracion', s)

# 2. Curvas de percentiles en función del trabajo hecho
xs = [i / 20 for i in range(1, 21)]; sub = sims[:6000]
tab = {x: [en(q, x) for q in sub] for x in xs}
real = [(3000, 1, 3750), (6000, 2, 7500), (9000, 3, 11250), (12000, 4, 15000), (16200, 5, 19620), (20400, 6, 24240), (21600, 7, 25560), (22800, 8, 26880), (24000, 9, 28200), (26000, 10, 30300), (28000, 11, 32400)]
s = cab(760, 380)
for j, (tit, fy, ys, ymax, col) in enumerate((('Tiempo (semanas)', lambda v: num(v), (0, 3, 6, 9, 12), 13, 1), ('Coste (miles de euros)', lambda v: num(v / 1000), (0, 10000, 20000, 30000), 37000, 2))):
    a, b = 60 + 375 * j, 365 + 375 * j
    X = lambda x: a + (b - a) * x; Y = lambda v: 310 - 250 * v / ymax
    s += ejes(X, Y, (0, .25, .5, .75, 1), ys, lambda v: f'{int(v * 100)} %', fy, 'Trabajo hecho (EV / BAC)', '', a, b, 310, 60) + texto(a, 34, tit, 14, peso=600)
    q = [(0, 0, 0)] + [(x, pct([v[col - 1] for v in tab[x]], .1), pct([v[col - 1] for v in tab[x]], .9)) for x in xs]
    s += '<polygon points="' + ' '.join(f'{X(x):.1f},{Y(h):.1f}' for x, l, h in q) + ' ' + ' '.join(f'{X(x):.1f},{Y(l):.1f}' for x, l, h in reversed(q)) + '" fill="#cfe1f5"/>\n'
    s += poli([(X(0), Y(0))] + [(X(ev / BAC), Y((t, c)[col - 1])) for ev, t, c in real], ROJO, 2.5) + ''.join(punto(X(ev / BAC), Y((t, c)[col - 1]), ROJO, 3) for ev, t, c in real)
    s += texto(X(.98), Y(q[-1][1] * .4), 'Banda del 80 %', 13, AZUL, 'end', 600) + texto(X(.45), Y((9.2, 27500)[j]), 'La nave', 13, ROJO, 'middle', 600)
guarda('11-triadas', s)
x4 = 12000 / BAC; e4 = [en(q, x4) for q in sims[:20000]]
t4, c4 = [v[0] for v in e4], [v[1] for v in e4]
print('al 42,9 %%: t P10 %.2f P50 %.2f P90 %.2f P99 %.2f max %.2f; c P10 %.0f P50 %.0f P90 %.0f max %.0f; rango nave t %.4f c %.4f' % (pct(t4, .1), pct(t4, .5), pct(t4, .9), pct(t4, .99), max(t4), pct(c4, .1), pct(c4, .5), pct(c4, .9), max(c4), rango(t4, 4), rango(c4, 15000)))

# 3. Tiempo y coste a la vez, con el 50 % del trabajo hecho
e5 = [en(q, .5) for q in sims[:20000]]; t5, c5 = [v[0] for v in e5], [v[1] for v in e5]
P = {'1': (3.95, 15650), '2': (3.52, 15650)}
def cerca(p, e=e5, dt=.1, dc=350): return sum(1 for v in e if abs(v[0] - p[0]) < dt and abs(v[1] - p[1]) < dc) / len(e)
print('al 50 %%: t P10 %.2f P50 %.2f P90 %.2f; c P10 %.0f P50 %.0f P90 %.0f' % (pct(t5, .1), pct(t5, .5), pct(t5, .9), pct(c5, .1), pct(c5, .5), pct(c5, .9)))
for k, p in P.items(): print('punto', k, p, 'rango t %.2f c %.2f, vecinos %.4f' % (rango(t5, p[0]), rango(c5, p[1]), cerca(p)))
x0, x1, y0, y1 = 80, 560, 320, 30
X = lambda t: x0 + (x1 - x0) * (t - 2.9) / 1.9; Y = lambda c: y0 - (y0 - y1) * (c - 11500) / 7500
s = cab(760, 380) + ejes(X, Y, (3, 3.5, 4, 4.5), (12000, 14000, 16000, 18000), lambda v: num(v, 1), lambda v: num(v / 1000), 'Semanas hasta hacer la mitad del trabajo', '', x0, x1, y0, y1) + texto(x0 - 40, 18, 'Coste (miles de euros)', 13, SUAVE)
for lo, hi, vert in ((pct(t5, .1), pct(t5, .9), 1), (pct(c5, .1), pct(c5, .9), 0)):
    for v in (lo, hi): s += linea(X(v), y0, X(v), y1, SUAVE, 1, 'stroke-dasharray="3 4"') if vert else linea(x0, Y(v), x1, Y(v), SUAVE, 1, 'stroke-dasharray="3 4"')
for t, c in e5[:1500]:
    if x0 < X(t) < x1 and y1 < Y(c) < y0: s += f'<circle cx="{X(t):.1f}" cy="{Y(c):.1f}" r="2" fill="{AZUL}" fill-opacity=".28"/>'
for k, (t, c) in P.items(): s += punto(X(t), Y(c), VERDE if k == '1' else ROJO, 8) + texto(X(t), Y(c) + 4.5, k, 12, '#fff', 'middle', 700)
s += texto(x1 + 14, 90, 'Rayas: el 80 % central', 13, SUAVE) + texto(x1 + 14, 108, 'de cada magnitud', 13, SUAVE) + texto(x1 + 14, 150, '1 · normal', 14, VERDE, peso=600) + texto(x1 + 14, 174, '2 · anómalo', 14, ROJO, peso=600)
guarda('11-anomalia', s)

# 4. Probabilidad de cumplir según el estado al 50 %
ev = [(v, q[4], q[5]) for v, q in zip(e5, sims)]
for nom, p in (('como el plan', (3.4, 14000)), ('punto 1', P['1']), ('intermedio', (3.6, 14600))):
    w = [(T_, C_) for v, T_, C_ in ev if abs(v[0] - p[0]) < .12 and abs(v[1] - p[1]) < 450]
    print(nom, p, 'n', len(w), 'P(<=9) %.2f P(<=10) %.2f P(<=30000) %.2f media T %.2f C %.0f' % (sum(a <= 9 for a, _ in w) / len(w), sum(a <= 10 for a, _ in w) / len(w), sum(b <= 30000 for _, b in w) / len(w), sum(a for a, _ in w) / len(w), sum(b for _, b in w) / len(w)))

# 5. Qué actividad pesa más en la duración y en el coste (correlación)
def corr(a, b):
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    return sum((i - ma) * (j - mb) for i, j in zip(a, b)) / (sum((i - ma) ** 2 for i in a) * sum((j - mb) ** 2 for j in b)) ** .5
for k in DUR: print(k, 'con la duración %.2f, con el coste %.2f' % (corr([q[1][k] for q in sims], T), corr([q[2][k] for q in sims], C)))

# Qué actividad acompaña al plazo y cuál al coste (correlaciones de la tabla, calculadas por el portal).
s = cab(760, 290)
s += texto(300, 26, 'Con la duración total', 14.5, AZUL, 'end', 700) + texto(460, 26, 'Con el coste total', 14.5, ROJO, peso=700)
for i, (n, a, b) in enumerate((('Cimentación', .56, .18), ('Estructura', .74, .36), ('Fabricación', .01, .89), ('Montaje', .37, .24))):
    y = 44 + i * 52
    s += texto(380, y + 24, n, 14.5, ancla='middle', peso=700)
    for v, c, sg, x in ((a, AZUL, -1, 310), (b, ROJO, 1, 450)):
        w = max(240 * v, 2)
        s += rect(x - w if sg < 0 else x, y, w, 36, c, 'rx="3"') + texto(x + sg * (w + 8), y + 23, num(v, 2), 14, ancla='end' if sg < 0 else 'start', peso=600)
s += texto(380, 274, 'La estructura decide la fecha; la fabricación, la factura.', 14, ancla='middle', peso=600)
guarda('11-causas', s)
