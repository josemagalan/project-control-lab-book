"""Figuras del capítulo 5. Uso: python3 05-figuras.py"""
from comun import *

d = datos(); x0, x1, y0, y1 = 80, 720, 330, 40
X = lambda t: x0 + (x1 - x0) * t / 6
Y = lambda v: y0 - (y0 - y1) * v / 21000
s = cab(760, 390) + ejes(X, Y, range(7), range(0, 21001, 3000), str, num, 'Semana', 'Euros acumulados', x0, x1, y0, y1)
s += poli([(X(i), Y(v)) for i, v in enumerate(d['early'][:7])], GRIS)
s += poli([(X(0), Y(0))] + [(X(r['t']), Y(r['EV'])) for r in d['nave'][:4]], AZUL)
s += linea(X(4) - 7, Y(12000), X(3) + 6, Y(12000), AZUL, 2, 'marker-end="url(#fa)"') + linea(X(3), Y(12000), X(3), y0 - 2, AZUL, 2, 'stroke-dasharray="5 4" marker-end="url(#fa)"')
s += linea(X(4), Y(12000), X(4), y0, SUAVE, 1.2, 'stroke-dasharray="3 4"')
s += punto(X(4), Y(12000), AZUL, 6) + texto(X(4) + 12, Y(12000) + 5, 'Hoy: EV = 12.000 €', 14, AZUL, peso=600)
s += texto(X(4.55), Y(20000), 'Plan (PV)', 14, SUAVE, 'end', 600)
yy = Y(1700)
s += linea(X(3) + 4, yy, X(4) - 4, yy, ROJO, 2, 'marker-start="url(#fr)" marker-end="url(#fr)"') + texto(X(3.5), yy - 9, 'SV(t) = −1', 13, ROJO, 'middle', 600)
s += texto(X(3) - 8, Y(3400), 'ES = 3', 14, AZUL, 'end', 700) + texto(X(4) + 8, Y(1200), 'AT = 4', 14, SUAVE, peso=700)
guarda('05-es', s)

n = d['late']; x0, x1, y0, y1 = 80, 640, 300, 40
X = lambda t: x0 + (x1 - x0) * (t - 1) / 12
Y = lambda v: y0 - (y0 - y1) * (v - .5) / .55
s = cab(760, 360) + ejes(X, Y, range(1, 14), (.5, .6, .7, .8, .9, 1), str, lambda v: num(v, 1), 'Semana', 'Índice', x0, x1, y0, y1)
s += linea(X(10), y0, X(10), y1, SUAVE, 1, 'stroke-dasharray="4 4"') + texto(X(10) - 6, y1 + 6, 'fin del plan', 12, SUAVE, 'end')
s += linea(x0, Y(1), x1, Y(1), SUAVE, 1)
for k, c, t in (('SPI', GRIS, 'SPI: 1,00'), ('SPIt', AZUL, 'SPI(t): 0,77')):
    s += poli([(X(r['t']), Y(r[k])) for r in n], c, 3) + punto(x1, Y(n[-1][k]), c) + texto(x1 + 10, Y(n[-1][k]) + 5, t, 14, SUAVE if c == GRIS else c, peso=600)
guarda('05-spi', s)
