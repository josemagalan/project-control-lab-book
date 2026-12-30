"""Figuras del capítulo 1. Solo biblioteca estándar. Uso, desde figuras/: python3 01-figuras.py

01-tres-obras.svg: previsto, hecho y gastado en las tres obras (valores de js/core/start.js de la herramienta).
01-ciclo.svg: el ciclo de control.
"""
GRIS, AZUL, ROJO, TINTA, SUAVE = '#8a8984', '#2a78d6', '#e34948', '#1c1c1f', '#5c5c63'
CAB = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="system-ui, Segoe UI, Roboto, Arial, sans-serif">\n<rect width="{w}" height="{h}" fill="#fff"/>\n'


def euros(v):
    return f'{v:,}'.replace(',', '.') + ' €'


def texto(x, y, s, tam=14, color=TINTA, ancla='start', peso=400):
    return f'<text x="{x}" y="{y}" font-size="{tam}" fill="{color}" text-anchor="{ancla}" font-weight="{peso}">{s}</text>\n'


def tres_obras():
    plan, gasto = 16500, 15000
    obras = [('Obra 1', 16500, 'Ahorra'), ('Obra 2', 15000, 'Va tarde'), ('Obra 3', 12000, 'Va tarde y sale cara')]
    w, h, x0, esc = 760, 330, 230, 380 / 18000
    s = CAB.format(w=w, h=h)
    y = 14
    for nombre, hecho, nota in obras:
        s += texto(16, y + 42, nombre, 16, peso=700) + texto(16, y + 62, nota, 13, SUAVE)
        for i, (et, v, c) in enumerate((('Previsto', plan, GRIS), ('Hecho', hecho, AZUL), ('Gastado', gasto, ROJO))):
            yy = y + 12 + i * 26
            s += texto(x0 - 8, yy + 14, et, 13, SUAVE, 'end')
            s += f'<rect x="{x0}" y="{yy}" width="{v * esc:.1f}" height="19" rx="3" fill="{c}"/>\n'
            s += texto(round(x0 + v * esc + 8, 1), yy + 14, euros(v), 13, peso=600)
        y += 106
        if nombre != 'Obra 3':
            s += f'<line x1="16" x2="{w - 16}" y1="{y - 4}" y2="{y - 4}" stroke="#dddbd4"/>\n'
    return s + '</svg>\n'


def ciclo():
    w, h = 760, 300
    s = CAB.format(w=w, h=h)
    s += f'<defs><marker id="f" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{SUAVE}"/></marker></defs>\n'
    cajas = [
        (20, 30, 'Planificar', 'una sola línea base', '2'), (210, 30, 'Medir', 'lo hecho y lo gastado', '3'),
        (400, 30, 'Comparar', 'variaciones e índices', '4 y 5'), (590, 30, 'Proyectar', 'coste y fecha finales', '6'),
        (590, 170, 'Localizar', 'dónde está y por qué', '7'), (400, 170, 'Decidir', 'actuar o cambiar el plan', '8'),
    ]
    for x, y, t, d, c in cajas:
        s += f'<rect x="{x}" y="{y}" width="150" height="88" rx="10" fill="#e7f0fa" stroke="{AZUL}" stroke-width="1.5"/>\n'
        s += texto(x + 75, y + 28, t, 16, ancla='middle', peso=700) + texto(x + 75, y + 50, d, 12.5, ancla='middle')
        s += texto(x + 75, y + 72, ('capítulos ' if 'y' in c else 'capítulo ') + c, 12, SUAVE, 'middle')
    def flecha(d):
        return f'<path d="{d}" fill="none" stroke="{SUAVE}" stroke-width="2" marker-end="url(#f)"/>\n'
    for x in (170, 360, 550):
        s += flecha(f'M{x} 74H{x + 38}')
    s += flecha('M665 118V168') + flecha('M590 214H552')
    s += flecha('M400 200H285V120')
    s += texto(296, 192, 'sigue el plan', 12.5, SUAVE)
    s += flecha('M400 236H95V120')
    s += texto(106, 228, 'cambio aprobado: nueva línea base', 12.5, SUAVE)
    return s + '</svg>\n'


for nombre, f in (('01-tres-obras', tres_obras), ('01-ciclo', ciclo)):
    with open(f'{nombre}.svg', 'w', encoding='utf-8') as fh:
        fh.write(f())

from comun import cab, caja, guarda, linea, parrafo, rect, trazo  # noqa: E402
from comun import VERDE, REJA, texto as tx  # noqa: E402


def fabrica():
    """Con qué se compara en una fábrica y en un proyecto, y qué margen queda."""
    s = cab(760, 330)
    s += tx(20, 28, 'En la fábrica', 17, peso=700) + tx(20, 48, 'cada unidad se compara con las anteriores', 13, SUAVE)
    for i in range(12):
        s += rect(20 + i * 60, 64, 46, 34, ROJO if i == 7 else AZUL, 'rx="5"')
    s += tx(463, 117, 'sale mal…', 12.5, ROJO, 'middle', 600) + trazo('M446 128V138H522V104', VERDE, 2, 'marker-end="url(#f)"') + tx(534, 140, '…y se corrige en la siguiente', 12.5, VERDE, peso=600)
    s += linea(20, 160, 740, 160, REJA, 1.5)
    s += tx(20, 190, 'En el proyecto', 17, peso=700) + tx(20, 210, 'la única unidad se compara con un plan, y solo se corrige lo que falta', 13, SUAVE)
    for i, f in enumerate((.25, .55, .85)):
        y = 228 + i * 32
        w = 560 * f
        s += tx(20, y + 17, ('Pronto', 'A mitad', 'Al final')[i], 13, peso=600)
        s += rect(90, y, w, 24, '#c9c7c0') + rect(90 + w, y, 560 - w, 24, '#cfe6d8')
        s += tx(100, y + 17, 'ya no se cambia', 12.5, TINTA)
        s += tx(90 + w + 8, y + 17, 'aquí se puede recuperar', 12.5, VERDE, peso=600) if i < 2 else tx(656, y + 17, 'casi sin margen', 12, ROJO, peso=600)
    guarda('01-fabrica', s)


def decisiones():
    """La obra 2, con una semana de retraso: tres respuestas a la misma desviación."""
    X = lambda t: 210 + 46 * t
    s = cab(760, 400)
    for t in range(11):
        s += linea(X(t), 34, X(t), 372, REJA, 1) + (tx(X(t) + 23, 390, str(t + 1), 12, SUAVE, 'middle') if t < 10 else '')
    s += tx(X(0) - 10, 390, 'Semana', 12, SUAVE, 'end') + linea(X(9), 24, X(9), 372, VERDE, 2, 'stroke-dasharray="5 4"') + tx(X(9), 18, 'entrega prevista', 12.5, VERDE, 'middle', 600)
    casos = (('Aceptar el retraso', 'sin coste de aceleración', 5, 4, 10, ROJO), ('Acortar la estructura', '+2.000 €', 5, 3, 9, VERDE), ('Acortar la fabricación', '+800 €', 4, 4, 10, ROJO))
    for i, (n, c, fab, est, fin, col) in enumerate(casos):
        y = 44 + i * 112
        s += tx(16, y + 32, n, 15, peso=700) + tx(16, y + 52, c, 13, SUAVE) + tx(16, y + 74, f'Entrega: semana {fin}', 13.5, col, peso=700)
        def b(t0, d, yy, r, c, claro=False):
            return rect(X(t0) + 1, yy, 46 * d - 2, 26, c, 'rx="4"') + tx(X(t0) + 23 * d, yy + 18, r, 12.5, TINTA if claro else '#fff', 'middle', 600)
        s += b(0, 4, y + 8, 'Cimentación', '#b9342f') + b(4, est, y + 8, 'Estructura', '#b9342f') + b(4 + est, 2, y + 8, 'Montaje', '#b9342f')
        s += b(0, fab, y + 42, 'Fabricación', '#d8d6cf', True)
        s += trazo(f'M{X(fab)} {y + 55}H{X(4 + est) - 3}', GRIS, 1.5, 'stroke-dasharray="4 3"') + (tx((X(fab) + X(4 + est)) / 2, y + 73, 'espera a la estructura', 12, SUAVE, 'middle'))
        if i < 2:
            s += linea(16, y + 100, 744, y + 100, '#dddbd4', 1)
    guarda('01-decisiones', s)


fabrica()
decisiones()


def dos_informes():
    """Los mismos dos informes en dos obras; en el taller, distinto trabajo hecho."""
    s = cab(760, 350)
    for x, n, hechas, col in ((130, 'Tu obra', 3, ROJO), (450, 'La de al lado', 4, AZUL)):
        s += tx(x, 22, n, 17, peso=700)
        for y, a, b, c in ((36, 'Gasto', '1.500 € menos', 'de lo previsto'), (110, 'Calendario', 'Semana 10', 'una semana tarde')):
            s += rect(x, y, 290, 62, '#f3f2ee', 'rx="8"') + tx(x + 16, y + 37, a, 14, SUAVE) + tx(x + 274, y + 27, b, 16, ancla='end', peso=700) + tx(x + 274, y + 47, c, 13, SUAVE, 'end')
        for i in range(5):
            s += rect(x + i * 58, 232, 54, 38, col if i < hechas else '#fff', f'rx="4" stroke="{col if i < hechas else GRIS}" stroke-width="1.5"' + ('' if i < hechas else ' stroke-dasharray="4 3"'))
        s += tx(x, 294, f'{hechas} de las 5 semanas de fabricación', 14, col, peso=700)
    s += tx(16, 96, 'Los informes', 14, peso=700) + tx(16, 115, 'son iguales', 13, SUAVE)
    s += tx(16, 247, 'El taller,', 14, peso=700) + tx(16, 266, 'no', 13, SUAVE)
    s += linea(16, 198, 744, 198, REJA, 1.5) + tx(380, 334, 'Las dos han gastado 15.000 €', 14, SUAVE, 'middle', 600)
    guarda('01-dos-informes', s)


dos_informes()
