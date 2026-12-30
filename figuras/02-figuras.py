"""Figuras del capítulo 2. Uso: python3 02-figuras.py (los datos salen de datos.cjs)."""
from comun import *

s = cab(760, 300)
def nodo(xc, y, t, v, w=150, hoja=False):
    return caja(xc - w / 2, y, w, 54, '#fff' if hoja else '#e7f0fa') + texto(xc, y + 23, t, 14, ancla='middle', peso=600) + texto(xc, y + 42, num(v) + ' €', 13, SUAVE, 'middle')
def rama(x1, y1, x2, y2):
    m = (y1 + y2) / 2
    return f'<path d="M{x1} {y1}V{m}H{x2}V{y2}" fill="none" stroke="{SUAVE}" stroke-width="1.5"/>\n'
s += rama(395, 70, 195, 116) + rama(395, 70, 455, 116) + rama(395, 70, 645, 116)
s += rama(195, 170, 100, 224) + rama(195, 170, 280, 224) + rama(455, 170, 455, 224) + rama(645, 170, 645, 224)
s += nodo(395, 16, 'Nave pequeña', 28000, 170) + nodo(195, 116, 'Obra civil', 9000) + nodo(455, 116, 'Taller', 15000) + nodo(645, 116, 'Montaje', 4000)
for x, t, v in ((100, 'Cimentación', 3000), (280, 'Estructura', 6000), (455, 'Fabricación', 15000), (645, 'Montaje y acabados', 4000)):
    s += nodo(x, 224, t, v, 160, True)
guarda('02-edt', s)

d = datos(); x0, x1, y0, y1 = 80, 720, 320, 40
X = lambda t: x0 + (x1 - x0) * t / 9
Y = lambda v: y0 - (y0 - y1) * v / 28000
s = cab(760, 380) + ejes(X, Y, range(10), range(0, 28001, 7000), str, num, 'Semana', 'Euros acumulados', x0, x1, y0, y1)
s += linea(X(4), y0, X(4), y1, REJA, 1.5, 'stroke-dasharray="4 4"')
s += poli([(X(i), Y(v)) for i, v in enumerate(d['early'])], GRIS) + poli([(X(i), Y(v)) for i, v in enumerate(d['tarde'])], AZUL)
s += texto(X(3.9), Y(18600), 'Lo antes posible', 14, SUAVE, 'end', 600) + texto(X(5.6), Y(14200), 'Lo más tarde posible', 14, AZUL, peso=600)
s += punto(X(4), Y(12000), ROJO, 6) + linea(X(2.65), Y(12000), X(3.93), Y(12000), ROJO, 1) + texto(X(2.6), Y(12000) + 4, 'Obra 3: 12.000 €', 13, ROJO, 'end', 600)
for v in (d['early'][4], d['tarde'][4]):
    s += punto(X(4), Y(v), TINTA, 3.5) + texto(X(4) + 9, Y(v) + (14 if v < 12000 else 15), num(v) + ' €', 13)
guarda('02-curvas', s)

# Las reservas: qué cubre cada capa y quién la usa. Sin escala.
s = cab(760, 330)
capas = ((40, 56, '#e3b04b', TINTA, 'Reserva de gestión', 'lo que nadie previó', 'La dirección, con', 'autorización expresa'),
         (100, 56, '#8dbbea', TINTA, 'Reserva para contingencias', 'riesgos identificados', 'Quien dirige', 'el proyecto'),
         (160, 130, AZUL, '#fff', 'Trabajo planificado', 'la suma de las actividades', 'Quien responde de', 'cada cuenta de control'))
s += texto(330, 26, 'Para qué es', 13, SUAVE, 'middle') + texto(500, 26, 'Quién lo usa', 13, SUAVE)
for y, h, c, tc, t1, t2, q1, q2 in capas:
    s += rect(190, y, 280, h, c, 'rx="4"') + texto(330, y + h / 2 - 3, t1, 15, tc, 'middle', 700) + texto(330, y + h / 2 + 16, t2, 13, tc, 'middle')
    s += texto(500, y + h / 2 - 3, q1, 13.5) + texto(500, y + h / 2 + 15, q2, 13.5)
def llave(x, a, b, t, c):
    m = (a + b) / 2
    return trazo(f'M{x + 10} {a}H{x}V{b}H{x + 10}', c, 2, '') + parrafo(x - 8, m - 9 * (len(t) - 1) + 4, t, 13, c, 'end', 600)
s += llave(168, 162, 288, ('BAC en', 'este libro'), AZUL) + llave(88, 102, 288, ('Línea base', 'según', 'el PMI'), TINTA)
s += texto(330, 316, 'Una petición nueva del cliente no sale de aquí: cambia el alcance y el presupuesto.', 13, SUAVE, 'middle')
guarda('02-reservas', s)
