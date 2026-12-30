"""Figuras del capítulo 3. Uso: python3 03-figuras.py"""
from comun import *

# El 90 %: curva ilustrativa, sin datos.
x0, x1, y0, y1 = 80, 700, 300, 50
X = lambda t: x0 + (x1 - x0) * t / 10
Y = lambda v: y0 - (y0 - y1) * v / 100
s = cab(760, 350)
for v in (0, 50, 90, 100):
    s += linea(x0, Y(v), x1, Y(v), REJA, 1) + texto(x0 - 8, Y(v) + 4, f'{v} %', 12, SUAVE, 'end')
s += linea(x0, y0, x1, y0, SUAVE, 1) + texto(x1, y0 + 24, 'Tiempo', 13, SUAVE, 'end')
s += rect(X(4.4), Y(100), X(9) - X(4.4), Y(0) - Y(100), '#fdf1f1') + linea(x0, Y(90), x1, Y(90), REJA, 1)
dicho = [(0, 0), (1, 28), (2, 54), (3, 74), (4.4, 88), (6, 91), (7.5, 93), (9, 96), (10, 100)]
s += poli([(X(a), Y(b)) for a, b in dicho], ROJO, 3) + linea(X(0), Y(0), X(10), Y(100), AZUL, 3)
s += texto(X(1.7), Y(66), 'Lo que se dice', 14.5, ROJO, 'end', 700) + texto(X(5.6), Y(38), 'Lo que hay', 14.5, AZUL, peso=700)
s += texto((X(4.4) + X(9)) / 2, Y(100) - 14, '«casi terminado»', 14, ROJO, 'middle', 600)
s += linea(X(5), Y(53), X(5), Y(86), SUAVE, 1.5, 'marker-start="url(#f)" marker-end="url(#f)"') + texto(X(5) + 9, Y(80), 'lo que aún', 13, SUAVE) + texto(X(5) + 9, Y(80) + 17, 'nadie ha visto', 13, SUAVE)
guarda('03-noventa', s)

# Cinco reglas: valor que se gana según el trabajo hecho.
reglas = [('0/100', [(0, 0), (100, 0), (100, 100)], 0), ('25/75', [(0, 0), (0, 25), (100, 25), (100, 100)], 25), ('50/50', [(0, 0), (0, 50), (100, 50), (100, 100)], 50),
          ('Hitos cada 25 %', [(0, 0), (25, 0), (25, 25), (50, 25), (50, 50), (75, 50), (75, 75), (100, 75), (100, 100)], 25), ('Medición física', [(0, 0), (100, 100)], 40)]
s = cab(760, 250); a = 118
for i, (n, p, g) in enumerate(reglas):
    x, y = 24 + i * 148, 180
    X = lambda v: x + a * v / 100
    Y = lambda v: y - a * v / 100
    s += rect(x, y - a, a, a, '#f7f6f2') + linea(X(0), Y(0), X(100), Y(100), '#c9c7c0', 1.5, 'stroke-dasharray="4 3"')
    s += poli([(X(u), Y(v)) for u, v in p], AZUL, 3)
    s += linea(X(40), y, X(40), Y(g), ROJO, 1.5, 'stroke-dasharray="3 3"') + punto(X(40), Y(g), ROJO, 5.5)
    s += texto(x + a / 2, 46, n, 14, ancla='middle', peso=700) + texto(x + a / 2, 206, f'gana el {g} %', 13.5, ROJO, 'middle', 700)
s += texto(24, 20, 'Valor ganado (vertical) según el trabajo hecho (horizontal). El punto rojo: un paquete hecho al 40 %.', 13, SUAVE)
s += texto(24, 236, 'De trazos, el valor que se ganaría si se pudiera medir exactamente.', 12.5, SUAVE)
guarda('03-reglas', s)

# Los relojes de la contabilidad.
s = cab(760, 250)
s += linea(40, 120, 730, 120, SUAVE, 2.5, 'marker-end="url(#f)"')
pasos = ((95, 'Se firma', 'el pedido', 'Coste comprometido', GRIS), (235, 'Se paga', 'un anticipo', 'Salida de dinero', GRIS), (385, 'Se hace', 'el trabajo', 'COSTE REAL (AC)', ROJO), (535, 'Llega', 'la factura', 'Gasto contable', GRIS), (670, 'Se paga', 'el resto', 'Salida de dinero', GRIS))
s += caja(312, 22, 146, 168, '#fdecec', ROJO, 2)
for x, t1, t2, d, c in pasos:
    fuerte = c == ROJO
    s += linea(x, 78, x, 120, c, 1.5) + punto(x, 120, c, 9 if fuerte else 6)
    s += texto(x, 50, t1, 14, ancla='middle', peso=700) + texto(x, 68, t2, 14, ancla='middle', peso=700)
    s += texto(x, 150, d, 13, ROJO if fuerte else SUAVE, 'middle', 700 if fuerte else 400)
s += texto(385, 172, 'y valor ganado (EV)', 13, AZUL, 'middle', 700)
s += texto(385, 222, 'EV y AC hablan del mismo trabajo, en la misma fecha de corte', 14, TINTA, 'middle', 600)
guarda('03-relojes', s)

# El esfuerzo continuo diluye el retraso: ejemplo inventado, 6.000/10.000 y 11.000/15.000.
s = cab(760, 270); esc = 480 / 15000
def par(y, t, pv, ev, loe, pct):
    r = texto(16, y + 16, t, 14.5, peso=700)
    for k, (n, v, c) in enumerate((('Previsto', pv, GRIS), ('Hecho', ev, AZUL))):
        yy = y + 28 + k * 30
        r += texto(92, yy + 16, n, 13, SUAVE, 'end') + rect(100, yy, v * esc, 23, c)
        if loe:
            r += rect(100 + v * esc, yy, loe * esc, 23, '#e3b04b') + texto(100 + (v + loe / 2) * esc, yy + 16, 'dirección', 12.5, TINTA, 'middle', 600)
        r += texto(108, yy + 16, num(v) + ' €', 13, '#fff', peso=600)
    return r + texto(744, y + 58, pct, 26, ROJO, 'end', 700) + texto(744, y + 78, 'de lo previsto', 12.5, SUAVE, 'end')
s += par(14, 'La obra', 10000, 6000, 0, '60 %') + linea(16, 124, 744, 124, REJA, 1.5) + par(136, 'La obra y la dirección, sumadas', 10000, 6000, 5000, '73 %')
s += texto(380, 258, 'El hueco que falta mide lo mismo en los dos casos: 4.000 €', 13.5, TINTA, 'middle', 600)
guarda('03-continuo', s)
