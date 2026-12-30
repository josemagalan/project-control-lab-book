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
