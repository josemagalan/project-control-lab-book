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

# De los papeles a los índices (el cercado, semana 3).
s = cab(760, 360)
col = ((SUAVE, '#f3f2ee', 'El plan', ('qué debía', 'estar hecho'), 'PV', '6.600 €'), (AZUL, '#e7f0fa', 'Los partes', ('qué está hecho,', 'valorado con el plan'), 'EV', '3.900 €'), (ROJO, '#fdecec', 'Los apuntes', ('qué ha costado', 'ese mismo trabajo'), 'AC', '4.550 €'))
for i, (c, f, t, d_, k, v) in enumerate(col):
    x = 40 + i * 250; m = x + 90
    s += caja(x, 16, 180, 84, '#fff', c) + texto(m, 42, t, 16, ancla='middle', peso=700) + parrafo(m, 64, d_, 13, SUAVE, 'middle')
    s += linea(m, 100, m, 142, SUAVE, 2, 'marker-end="url(#f)"')
    s += caja(x + 20, 146, 140, 60, f, c, 2) + texto(m, 171, k, 18, c, 'middle', 700) + texto(m, 194, v, 14.5, ancla='middle')
s += trazo('M130 206V256H160') + trazo('M380 206V256H300', AZUL, 2, 'marker-end="url(#fa)"') + trazo('M400 206V256H460', AZUL, 2, 'marker-end="url(#fa)"') + trazo('M630 206V256H602')
for x, n, f, e in ((164, 'SPI = EV / PV', '0,59', 'mucho menos de lo previsto'), (464, 'CPI = EV / AC', '0,86', 'cada euro rinde 86 céntimos')):
    s += caja(x, 230, 134, 60, '#fff', TINTA) + texto(x + 67, 254, n, 13.5, ancla='middle', peso=600) + texto(x + 67, 279, f, 18, ancla='middle', peso=700) + texto(x + 67, 312, e, 13, SUAVE, 'middle')
s += texto(380, 346, 'El EV está en los dos índices: si el avance está mal medido, fallan los dos.', 13.5, ancla='middle', peso=600)
guarda('04-datos', s)

# TCPI: el trabajo que falta y el dinero que queda (la nave, semana 4).
s = cab(760, 240); esc = 470 / 16000
for y, t1, t2, v, c in ((20, 'Trabajo que falta', 'BAC − EV', 16000, AZUL), (82, 'Dinero que queda', 'BAC − AC', 13000, ROJO), (158, 'Trabajo que compra', 'a 0,80 € por euro', 10400, '#e9a3a2')):
    s += texto(176, y + 17, t1, 14, ancla='end', peso=700) + texto(176, y + 35, t2, 12.5, SUAVE, 'end') + rect(190, y, v * esc, 42, c, 'rx="4"') + texto(204, y + 27, num(v) + ' €', 15, TINTA if v == 10400 else '#fff', peso=700)
X = lambda v: 190 + v * esc
s += linea(X(16000), 14, X(16000), 204, AZUL, 1.5, 'stroke-dasharray="5 4"')
s += linea(X(10400) + 6, 179, X(16000) - 4, 179, TINTA, 1.5, 'marker-start="url(#f)" marker-end="url(#f)"') + texto((X(10400) + X(16000)) / 2, 168, 'faltarían 5.600 €', 13.5, ancla='middle', peso=600)
s += texto(380, 230, 'Para llegar, cada euro que queda tendría que hacer 1,23 € de trabajo.', 13.5, ancla='middle', peso=600)
guarda('04-tcpi', s)

# Por qué el SPI acaba en 1: la reforma.
r_ = d['late']; x0, x1, y0, y1 = 80, 640, 310, 40
X = lambda t: x0 + (x1 - x0) * t / 13
Y = lambda v: y0 - (y0 - y1) * v / 32000
s = cab(760, 370) + rect(X(10), y1, X(13) - X(10), y0 - y1, '#fdf1f1') + ejes(X, Y, range(0, 14), range(0, 30001, 10000), str, num, 'Semana', 'Euros acumulados', x0, x1, y0, y1)
pv = [0] + [q['PV'] for q in r_]; ev = [0] + [q['EV'] for q in r_]
s += poli([(X(i), Y(v)) for i, v in enumerate(pv)], GRIS, 3) + poli([(X(i), Y(v)) for i, v in enumerate(ev)], AZUL, 3)
s += punto(X(10), Y(30000), GRIS) + punto(X(13), Y(30000), AZUL)
s += texto(X(10) - 8, Y(30000) - 10, 'Fin previsto: el PV se para', 13.5, SUAVE, 'end', 600) + texto(X(13) + 10, Y(30000) - 4, 'Fin real:', 13.5, AZUL, peso=700) + texto(X(13) + 10, Y(30000) + 14, 'SPI = 1,00', 13.5, AZUL, peso=700)
s += texto(X(4.6), Y(18300), 'PV', 15, SUAVE, 'end', 700) + texto(X(7.4), Y(13400), 'EV', 15, AZUL, peso=700)
s += linea(X(10) + 3, Y(3500), X(13) - 3, Y(3500), ROJO, 1.5, 'marker-start="url(#fr)" marker-end="url(#fr)"') + texto(X(11.5), Y(5200), '3 semanas tarde', 13.5, ROJO, 'middle', 700)
guarda('04-defecto', s)
