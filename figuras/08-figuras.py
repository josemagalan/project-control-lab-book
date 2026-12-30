"""Figura del capítulo 8. Uso: python3 08-figuras.py"""
from comun import *

s = cab(760, 470); y = 14
filas = [('¿El dato es correcto?', 'No', 'Corregir la medición', 'y explicar qué ha cambiado'),
         ('¿Es el trabajo que se aprobó?', 'No', 'Tramitar el cambio', 'es otro alcance, no una desviación'),
         ('¿Afecta a la entrega o al coste final?', 'No', 'Vigilar', 'con una condición escrita para actuar'),
         ('¿Compensa actuar?', 'No', 'Aceptar', 'y comunicar la nueva previsión')]
for p, no, a, b in filas:
    s += caja(30, y, 320, 58) + texto(190, y + 35, p, 15, ancla='middle', peso=600)
    s += linea(352, y + 29, 446, y + 29, SUAVE, 2, 'marker-end="url(#f)"') + texto(398, y + 21, no, 13, SUAVE, 'middle')
    s += caja(450, y, 280, 58, '#f3f2ee', GRIS) + texto(590, y + 25, a, 15, ancla='middle', peso=700) + texto(590, y + 44, b, 12.5, SUAVE, 'middle')
    s += linea(190, y + 60, 190, y + 93, SUAVE, 2, 'marker-end="url(#f)"') + texto(202, y + 82, 'Sí', 13, SUAVE)
    y += 96
s += caja(30, y, 700, 58, '#e6f4ec', VERDE, 2) + texto(380, y + 25, 'Actuar sobre el trabajo que falta', 15, ancla='middle', peso=700) + texto(380, y + 44, 'y comprobar en el siguiente control si ha servido', 12.5, SUAVE, 'middle')
guarda('08-decision', s)

# Las opciones caducan (criticalScenario(1, 0) y crashable de js/core/advanced.js).
X = lambda t: 190 + 52 * t
s = cab(760, 320)
s += texto(X(0), 22, 'Se puede decidir hasta el final de la semana…', 13, SUAVE)
for t in range(1, 10):
    s += texto(X(t) - 26, 46, str(t), 13, SUAVE, 'middle')
for i, (n, c, h, sirve) in enumerate((('Cimentación', '1.500 €', 2, True), ('Estructura', '2.000 €', 6, True), ('Montaje', '2.500 €', 8, True), ('Fabricación', '800 €', 3, False))):
    y = 58 + i * 52
    s += texto(180, y + 17, n, 14.5, ancla='end', peso=700) + texto(180, y + 34, '+' + c, 13, SUAVE, 'end')
    s += rect(X(0), y, X(9) - X(0), 38, '#f3f2ee') + rect(X(0), y, X(h) - X(0), 38, VERDE if sirve else '#c9c7c0', 'rx="3"')
    s += texto(X(0) + 10, y + 24, 'recupera la semana' if h > 2 and sirve else ('recupera' if sirve else 'tiene holgura: no sirve'), 13, '#fff' if sirve else TINTA, peso=600)
    s += texto(X(h) + 10, y + 24, 'demasiado tarde' if h < 8 else 'tarde', 12.5, SUAVE)
s += texto(380, 298, 'Esperar encarece: primero se pierde la opción de 1.500 € y después la de 2.000.', 13.5, ancla='middle', peso=600)
guarda('08-opciones', s)

# Tres reglas para medir lo mismo (la puerta de carga).
s = cab(760, 366); esc = 680 / 34000
for i, (t, d_, b, c, v) in enumerate((('Hacerlo sin decirlo', 'la regla no cambia', 28000, GRIS, '6.000 € de más, y parte no es culpa del equipo'), ('Aprobar el cambio', 'la regla crece lo que crece el trabajo', 31000, VERDE, '3.000 € de más: el sobrecoste de verdad'), ('Copiar la realidad en el plan', 'la regla se estira hasta que todo encaja', 34000, ROJO, '0 € de más: el problema ya no se ve'))):
    y = 14 + i * 120
    s += texto(20, y + 14, f'{t}<tspan dx="10" font-size="13" font-weight="400" fill="{SUAVE}">{d_}</tspan>', 15, peso=700)
    s += rect(20, y + 26, 34000 * esc, 20, '#9fc3ec') + texto(30, y + 41, 'coste final previsto: 34.000 €', 13, peso=600)
    w = b * esc
    s += f'<rect x="20" y="{y + 50}" width="{w:.1f}" height="24" fill="#fbf3dc" stroke="{c}" stroke-width="2"/>\n'
    n = 28 if i != 1 else 31
    for k in range(1, n):
        s += linea(20 + w * k / n, y + 50, 20 + w * k / n, y + (62 if k % 7 == 0 else 57), c, 1.2)
    s += texto(20 + w - 6, y + 71, num(b) + ' €', 12.5, TINTA, 'end', 700)
    if b < 34000: s += rect(20 + w + 1, y + 26, (34000 - b) * esc - 1, 20, ROJO)
    s += texto(30, y + 92, v, 13, ROJO if i != 1 else VERDE, peso=600)
guarda('08-goma', s)
