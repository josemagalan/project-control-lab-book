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

# La nave industrial, pesada por euros y por semanas (examples.js, «decoupled»), en la semana 6.
s = cab(760, 290)
acts = [('Estructura y cubierta', 48000, 8, AZUL), ('Licencias', 600, 3, ROJO), ('Documentación', 800, 5, ROJO), ('Señalización', 700, 4, ROJO), ('Formación', 500, 4, ROJO), ('Entrega', 1400, 1, '#c9c7c0')]
for y, t, k, ind, val, c in ((48, 'Si cada actividad pesa lo que cuesta', 1, 'SPI(t)', '0,97', VERDE), (176, 'Si cada actividad pesa lo que dura', 2, 'DPI', '0,74', ROJO)):
    tot = sum(a[k] for a in acts); x = 20
    s += texto(20, y - 12, t, 15, peso=700)
    for a in acts:
        w = 600 * a[k] / tot
        s += rect(x, y, w, 50, a[3], 'stroke="#fff" stroke-width="1"')
        if k == 2 and a[0] != 'Entrega':
            s += texto(x + w / 2, y + 23, a[0].split(' ')[0], 12 if a[2] > 3 else 11.5, '#fff', 'middle', 600) + texto(x + w / 2, y + 40, f'{a[2]} semanas', 11.5, '#fff', 'middle')
        elif k == 1 and a[0].startswith('Estr'):
            s += texto(x + w / 2, y + 31, 'Estructura y cubierta: 48.000 € de 52.000', 14.5, '#fff', 'middle', 600)
        x += w
    s += texto(690, y + 18, ind, 14, SUAVE, 'middle', 600) + texto(690, y + 45, val, 25, c, 'middle', 700)
s += rect(20, 258, 14, 14, AZUL) + texto(40, 270, 'va al día', 13) + rect(130, 258, 14, 14, ROJO) + texto(150, 270, 'se retrasa', 13) + rect(240, 258, 14, 14, '#c9c7c0') + texto(260, 270, 'sin empezar', 13)
s += linea(596, 102, 611, 118, SUAVE, 1) + texto(606, 132, 'las que se retrasan: el 5 % del dinero', 13, ROJO, 'end', 600)
guarda('05-pesos', s)
