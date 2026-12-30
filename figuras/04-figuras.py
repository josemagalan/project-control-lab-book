"""Figuras del capítulo 4. Uso: python3 04-figuras.py"""
from comun import *

d = datos(); n = d['nave']; x0, x1, y0, y1 = 80, 720, 320, 40
X = lambda t: x0 + (x1 - x0) * t / 9
Y = lambda v: y0 - (y0 - y1) * v / 28000
s = cab(760, 380) + ejes(X, Y, range(10), range(0, 28001, 7000), str, num, 'Semana', 'Euros acumulados', x0, x1, y0, y1)
s += linea(X(4), y0, X(4), y1, REJA, 1.5, 'stroke-dasharray="4 4"')
s += poli([(X(i), Y(v)) for i, v in enumerate(d['early'])], GRIS)
for k, c in (('AC', ROJO), ('EV', AZUL)):
    s += poli([(X(0), Y(0))] + [(X(r['t']), Y(r[k])) for r in n[:4]], c) + punto(X(4), Y(n[3][k]), c)
s += punto(X(4), Y(16500), GRIS)
F = 'marker-start="url(#f)" marker-end="url(#f)"'
s += linea(X(4) + 14, Y(12000), X(4) + 14, Y(15000), SUAVE, 1.5, F) + texto(X(4) + 24, Y(13500) + 5, 'CV = −3.000 €', 13, ROJO, peso=600)
s += linea(X(4) - 14, Y(12000), X(4) - 14, Y(16500), SUAVE, 1.5, F) + texto(X(4) - 24, Y(17400), 'SV = −4.500 €', 13, AZUL, 'end', 600)
s += linea(X(4) - 18, Y(16500), X(4), Y(16500), SUAVE, 1) + linea(X(4) - 18, Y(12000), X(4) + 18, Y(12000), SUAVE, 1) + linea(X(4), Y(15000), X(4) + 18, Y(15000), SUAVE, 1)
s += texto(X(6.6), Y(24800), 'Valor planificado (PV)', 14, SUAVE, 'end', 600)
s += texto(X(4) + 24, Y(9800), 'Valor ganado (EV): 12.000 €', 14, AZUL, peso=600)
s += linea(X(4) + 22, Y(10100), X(4) + 5, Y(11600), AZUL, 1)
s += texto(X(4) + 150, Y(13500) + 5, 'Coste real (AC): 15.000 €', 14, ROJO, peso=600)
guarda('04-curvas', s)

x0, x1, y0, y1 = 80, 720, 350, 40
X = lambda v: x0 + (x1 - x0) * (v - .65) / .45
Y = lambda v: y0 - (y0 - y1) * (v - .7) / .4
s = cab(760, 410)
s += f'<rect x="{X(1):.1f}" y="{y1}" width="{x1 - X(1):.1f}" height="{Y(1) - y1:.1f}" fill="#e6f4ec"/>\n<rect x="{x0}" y="{Y(1):.1f}" width="{X(1) - x0:.1f}" height="{y0 - Y(1):.1f}" fill="#fdecec"/>\n'
s += ejes(X, Y, (.7, .8, .9, 1, 1.1), (.7, .8, .9, 1, 1.1), lambda v: num(v, 2), lambda v: num(v, 2), 'SPI: avance frente al plan', 'CPI', x0, x1, y0, y1)
s += linea(X(1), y0, X(1), y1, SUAVE, 1) + linea(x0, Y(1), x1, Y(1), SUAVE, 1)
s += texto(x0 + 10, Y(1) + 20, 'Tarde y caro', 14, ROJO, peso=600) + texto(x0 + 10, y1 + 20, 'Tarde y barato', 14, SUAVE) + texto(x1 - 8, y1 + 20, 'Adelantado y barato', 13, VERDE, 'end', 600) + texto(x1 - 8, y0 - 12, 'Adelantado y caro', 14, SUAVE, 'end')
s += poli([(X(r['SPI']), Y(r['CPI'])) for r in n], AZUL, 2)
for r in n:
    s += punto(X(r['SPI']), Y(r['CPI']), AZUL, 4)
for t, dx, dy in ((1, 6, 20), (4, -6, 22), (6, 8, 18), (9, -8, -12), (11, 10, 5)):
    r = n[t - 1]; s += texto(X(r['SPI']) + dx, Y(r['CPI']) + dy, f'semana {t}', 13, peso=600, ancla='end' if dx < 0 else 'start')
guarda('04-cuadrante', s)
