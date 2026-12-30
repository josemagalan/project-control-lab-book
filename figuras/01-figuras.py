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
