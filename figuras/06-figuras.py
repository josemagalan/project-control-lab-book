"""Figura del capítulo 6. Uso: python3 06-figuras.py"""
from comun import *

n = datos()['nave'][:11]; x0, x1, y0, y1 = 80, 590, 300, 40
X = lambda t: x0 + (x1 - x0) * (t - 1) / 10
Y = lambda v: y0 - (y0 - y1) * (v - 8.5) / 4.5
s = cab(760, 360) + ejes(X, Y, range(1, 12), (9, 10, 11, 12, 13), str, lambda v: num(v), 'Semana en la que se hace la previsión', 'Duración prevista, en semanas', x0, x1, y0, y1)
a = [(X(r['t']), Y(r['ritmo'])) for r in n]; b = [(X(r['t']), Y(r['plan'])) for r in n]
s += '<polygon points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in a + b[::-1]) + '" fill="#e7f0fa"/>\n'
s += poli(a, AZUL) + poli(b, VERDE)
s += linea(x0, Y(11), x1, Y(11), ROJO, 1.5, 'stroke-dasharray="6 4"') + texto(x1 + 10, Y(11) + 5, 'Duró 11 semanas', 14, ROJO, peso=600)
s += texto(X(5), Y(12) - 14, 'Si se mantiene el ritmo actual', 14, AZUL, peso=600) + texto(X(5.2), Y(9.55), 'Si lo que falta va según el plan', 14, VERDE, peso=600)
guarda('06-abanico', s)

# Tres historias sobre lo que falta (la nave, semana 4).
_ac = [0] + [r['AC'] for r in datos()['nave'][:4]]
X = lambda t: 70 + 34 * t
Y = lambda v: 320 - 280 * v / 45000
s = cab(760, 370)
for v in (0, 15000, 28000):
    s += linea(70, Y(v), 480, Y(v), REJA if v else SUAVE, 1) + texto(62, Y(v) + 4, num(v), 12, SUAVE, 'end')
s += texto(76, Y(28000) - 7, 'presupuesto (BAC)', 12.5, SUAVE) + texto(22, 24, 'Euros gastados', 13, SUAVE)
s += linea(X(4), Y(0), X(4), 36, REJA, 1.5, 'stroke-dasharray="4 4"') + texto(X(2), 344, 'un hecho', 14, ancla='middle', peso=700) + texto(X(8), 344, 'una suposición', 14, ancla='middle', peso=700) + texto(X(4), 362, 'hoy', 13, SUAVE, 'middle')
hist = ((42500, ROJO, '42.500 €', ('«Además, correr', 'costará dinero»'), 0), (35000, '#b8791b', '35.000 €', ('«Lo que falta rendirá', 'como hasta ahora»'), 4), (31000, VERDE, '31.000 €', ('«La causa ya pasó»',), 22))
for v, c, e, t, dy in hist:
    s += linea(X(4), Y(15000), X(12), Y(v), c, 3, 'stroke-dasharray="8 5"') + punto(X(12), Y(v), c)
    s += texto(X(12) + 14, Y(v) + 6 + dy, e, 16, c, peso=700) + parrafo(X(12) + 100, Y(v) + (6 if len(t) == 1 else -2) + dy, t, 13.5)
s += poli([(X(i), Y(v)) for i, v in enumerate(_ac)], TINTA, 3.5) + punto(X(4), Y(15000), TINTA, 6) + texto(X(4) + 12, Y(15000) + 22, '15.000 € gastados', 13.5, peso=600)
guarda('06-historias', s)
