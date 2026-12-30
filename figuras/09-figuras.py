"""Figuras del capítulo 9 (Electrona; plan y ejecución de js/core/examples.js). Uso: python3 09-figuras.py"""
from comun import *

A = [('A', 'Materiales de X e Y', 0, 3, 0, 4), ('B', 'Puesta a punto', 0, 1, 0, 1), ('C', 'Materiales de Z', 0, 2, 0, 2), ('D', 'Fabricar Y', 3, 7, 4, 8), ('E', 'Fabricar Z', 2, 5, 2, 5), ('F', 'Fabricar X', 3, 6, 4, 9),
     ('G', 'Transportar X', 9, 1, 13, 1), ('H', 'Ensamblar YZ', 10, 2, 12, 2), ('I', 'Transportar YZ', 12, 1, 14, 1), ('J', 'Ensamblar XYZ', 13, 3, 15, 3), ('K', 'Envasar', 16, 1, 18, 1)]
CRIT = 'ADHIJK'; X = lambda t: 190 + 27 * t


def base(h, real):
    s = cab(760, h); y1 = 44 + 27 * 11
    for t in range(0, 21):
        s += linea(X(t), 40, X(t), y1, REJA, 1)
        if t: s += texto(X(t) - 13.5, y1 + 17, str(t), 12, SUAVE, 'middle')
    s += texto(180, y1 + 17, 'Día', 12.5, SUAVE, 'end')
    for i, (k, n, a, d, ra, rd) in enumerate(A):
        y = 44 + 27 * i; c = '#c23b36' if k in CRIT else '#7d8ea3'
        s += texto(180, y + 17, f'{k} · {n}', 13, ancla='end', peso=600 if k in CRIT else 400)
        if real:
            s += f'<rect x="{X(a)}" y="{y + 2}" width="{27 * d}" height="8" fill="#fff" stroke="{SUAVE}" stroke-width="1.2"/>\n' + rect(X(ra), y + 12, 27 * rd, 11, c)
        else:
            s += rect(X(a) + 1, y + 3, 27 * d - 2, 20, c, 'rx="3"')
    return s, y1


s, y = base(390, False)
s += rect(X(17), 40, 81, y - 40, '#e6f4ec', 'opacity="0.8"') + linea(X(17), 34, X(17), y, TINTA, 2) + linea(X(20), 34, X(20), y, VERDE, 2.5)
s += texto(X(17) - 24, 28, 'el plan acaba: 17', 13, ancla='end', peso=600) + texto(754, 28, 'prometido: 20', 13, VERDE, 'end', 700) + parrafo(X(18.5), 190, ('colchón', '3 días'), 13.5, VERDE, 'middle', 700)
s += rect(190, 368, 15, 13, '#c23b36') + texto(211, 379, 'camino crítico', 13) + rect(330, 368, 15, 13, '#7d8ea3') + texto(351, 379, 'con holgura', 13)
guarda('09-plan', s)

s, y = base(390, True)
for t in (5, 10, 14):
    s += linea(X(t), 34, X(t), y, AZUL, 2, 'stroke-dasharray="6 4"') + texto(X(t), 28, f'día {t}', 13, AZUL, 'middle', 700)
s += linea(X(19), 36, X(19), y, TINTA, 2) + linea(X(20), 20, X(20), y, VERDE, 2.5) + texto(X(19) + 2, 30, 'fin: 19', 13, ancla='end', peso=700) + texto(754, 14, 'prometido: 20', 13, VERDE, 'end', 700)
s += f'<rect x="190" y="370" width="26" height="8" fill="#fff" stroke="{SUAVE}" stroke-width="1.2"/>\n' + texto(224, 379, 'plan', 13) + rect(280, 368, 26, 11, '#c23b36') + rect(308, 368, 26, 11, '#7d8ea3') + texto(342, 379, 'lo que ocurrió (en rojo, el camino crítico del plan)', 13)
guarda('09-real', s)

# Los tres controles: qué se sabía y qué se decidió.
s = cab(760, 316)
s += linea(30, 36, 738, 36, SUAVE, 2, 'marker-end="url(#f)"')
for i, (t, tt, f, c, col, dec) in enumerate((('Día 5', 'Todavía parece barato', '19', '56.100 o 60.100 €', 2, ('Vigilar, con una', 'condición escrita')), ('Día 10', 'El cliente pide un ensayo', '19, o 21 con ensayo', '58.700 o 60.400 €', 2, ('Ofrecer opciones', 'con precio y fecha')), ('Día 14', 'Solo queda ensamblar', '19', '60.400 €', 2, ('Confirmar la entrega', 'y comunicar el coste')))):
    x = 20 + i * 246; m = x + 114
    s += punto(m, 36, AZUL, 8) + caja(x, 58, 228, 246, '#fff', '#c9c7c0')
    s += texto(m, 84, t, 17, AZUL, 'middle', 700) + texto(m, 105, tt, 13.5, SUAVE, 'middle')
    s += texto(x + 14, 134, 'Entrega prevista', 12.5, SUAVE) + texto(x + 14, 153, 'día ' + f, 14.5, peso=700)
    s += texto(x + 14, 178, 'Coste previsto', 12.5, SUAVE) + texto(x + 14, 197, c, 14.5, peso=700)
    s += rect(x + 10, 214, 208, 78, '#e7f0fa', 'rx="7"') + texto(m, 235, 'Decisión', 12.5, AZUL, 'middle', 700) + parrafo(m, 256, dec, 14, ancla='middle', peso=600, salto=20)
guarda('09-controles', s)
