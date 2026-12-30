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
