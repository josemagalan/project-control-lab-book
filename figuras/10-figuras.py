"""Figuras del capítulo 10. Uso: python3 10-figuras.py"""
from comun import *

s = cab(760, 330)
P = (('1', '¿Me fío del dato?', 'regla de avance, costes completos, misma línea base'), ('2', '¿Cuánto ha costado lo hecho?', 'CPI y CV'), ('3', '¿Cómo vamos de plazo?', 'SPI(t) y SV(t); a veces, DPI'), ('4', '¿Dónde está?', 'actividad por actividad, y en la red'), ('5', '¿Qué consecuencia tiene?', 'previsión y decisión'))
for i, (n, t, d) in enumerate(P):
    y = 10 + i * 63; prim = i == 0
    s += caja(20, y, 470, 50, '#fdf3dd' if prim else '#e7f0fa', '#b8791b' if prim else AZUL) + punto(46, y + 25, '#b8791b' if prim else AZUL, 14) + texto(46, y + 30, n, 15, '#fff', 'middle', 700)
    s += texto(72, y + 21, t, 15, peso=700) + texto(72, y + 40, d, 13, SUAVE)
    if i < 4: s += linea(255, y + 50, 255, y + 61, SUAVE, 2, 'marker-end="url(#f)"')
s += trazo('M490 35H558', '#b8791b') + texto(524, 28, 'no', 13, '#b8791b', 'middle', 700) + caja(562, 10, 180, 76, '#fff', '#b8791b') + parrafo(652, 34, ('Primero se arregla', 'el dato. Lo demás', 'aún no significa nada.'), 13, ancla='middle')
s += trazo('M490 287H650V212', SUAVE) + parrafo(650, 160, ('Y en el siguiente', 'control, otra vez', 'desde la primera'), 13.5, SUAVE, 'middle')
guarda('10-preguntas', s)

s = cab(760, 440)
cx, cy = 400, 205
Q = ((60, 20, '#f3f2ee', SUAVE, 'Barato y tarde', ('Falta gente', 'Esperas que no cuestan dinero', 'Faltan costes por anotar')), (410, 20, '#e6f4ec', VERDE, 'Barato y adelantado', ('Buen rendimiento', 'Presupuesto y plazos holgados', 'Avance inflado o costes sin anotar')), (60, 215, '#fdecec', ROJO, 'Caro y tarde', ('Más difícil de lo pensado', 'Trabajo repetido', 'Presupuesto y plazos cortos')), (410, 215, '#fdf3dd', '#8f5d10', 'Caro y adelantado', ('Horas extra', 'Más equipo del previsto', 'Se ha adelantado lo caro')))
for x, y, f, c, t, l in Q:
    s += rect(x, y, 330, 175, f, 'rx="8"') + texto(x + 18 if x < 200 else x + 312, y + (30 if y < 100 else 74), t, 16.5, c, 'start' if x < 200 else 'end', 700)
    s += parrafo(x + 18 if x < 200 else x + 312, y + 62 + (0 if y < 100 else 42), l, 14, TINTA, 'start' if x < 200 else 'end', 400, 22)
s += f'<circle cx="{cx}" cy="{cy}" r="62" fill="#fff" stroke="{TINTA}" stroke-width="1.5"/>\n' + texto(cx, cy - 26, 'Todo cerca de 1', 13, ancla='middle', peso=700) + parrafo(cx, cy - 6, ('va bien, o un', 'problema tapa', 'a otro'), 13, SUAVE, 'middle', 400, 17)
s += linea(60, 410, 736, 410, SUAVE, 1.5, 'marker-end="url(#f)"') + texto(cx, 430, 'SPI(t) = 1', 13, SUAVE, 'middle') + texto(60, 430, 'tarde', 13, SUAVE) + texto(740, 430, 'adelantado', 13, SUAVE, 'end')
s += linea(44, 390, 44, 22, SUAVE, 1.5, 'marker-end="url(#f)"') + f'<text x="30" y="{cy}" font-size="13" fill="{SUAVE}" text-anchor="middle" transform="rotate(-90 30 {cy})">CPI = 1</text>\n<text x="30" y="390" font-size="13" fill="{SUAVE}" transform="rotate(-90 30 390)">caro</text>\n<text x="30" y="22" font-size="13" fill="{SUAVE}" text-anchor="end" transform="rotate(-90 30 22)">barato</text>\n'
guarda('10-mapa', s)

# El informe de las farolas: solo la gráfica, para leerla en vertical y en horizontal. Datos inventados.
pv = [0, 3000, 7500, 13500, 20000, 27000, 34000, 41000, 48000, 54500, 60000]; ev = [0, 3500, 9000, 16500, 25000, 34000]; ac = [0, 4000, 10500, 19000, 29000, 40000]
x0, x1, y0, y1 = 80, 690, 330, 30
X = lambda t: x0 + (x1 - x0) * t / 10
Y = lambda v: y0 - (y0 - y1) * v / 60000
s = cab(760, 390) + ejes(X, Y, range(11), range(0, 60001, 10000), str, num, 'Semana', 'Euros acumulados', x0, x1, y0, y1)
s += linea(X(5), y0, X(5), y1, SUAVE, 1.2, 'stroke-dasharray="4 4"') + texto(X(5) + 6, y1 + 12, 'hoy', 13, SUAVE)
s += linea(x0, Y(34000), x1, Y(34000), AZUL, 1.2, 'stroke-dasharray="4 4"')
s += poli([(X(i), Y(v)) for i, v in enumerate(pv)], GRIS) + poli([(X(i), Y(v)) for i, v in enumerate(ac)], ROJO, 2.5, 'stroke-dasharray="9 5"') + poli([(X(i), Y(v)) for i, v in enumerate(ev)], AZUL)
s += punto(X(5), Y(40000), ROJO) + punto(X(5), Y(34000), AZUL) + punto(X(5), Y(27000), GRIS)
s += texto(X(5) - 10, Y(40000) - 8, 'AC = 40.000 €', 14, ROJO, 'end', 600) + texto(X(5) - 44, Y(34000) - 7, 'EV = 34.000 €', 14, AZUL, 'end', 600) + texto(X(5) + 10, Y(27000) + 18, 'PV = 27.000 €', 14, SUAVE, peso=600)
s += texto(X(8.9), Y(56500), 'Plan (PV)', 14, SUAVE, 'end', 600)
guarda('10-lectura', s)
