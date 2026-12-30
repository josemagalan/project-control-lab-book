"""Tabla del glosario español–inglés. Se ejecuta como «pre-render» y escribe apendices/_glosario.md.

Cada entrada lleva el capítulo donde se explica y una expresión que tiene que aparecer en él: si el texto cambia y
el término desaparece, el guion se detiene.
"""
import re
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CAP = {1: ('01-como-va', 'como'), 2: ('02-un-solo-plan', 'plan'), 3: ('03-medir', 'medir'),
       4: ('04-valor-ganado', 'valor'), 5: ('05-tiempo', 'tiempo'), 6: ('06-proyectar', 'proyectar'),
       7: ('07-localizar', 'localizar'), 8: ('08-decidir', 'decidir'), 11: ('11-incertidumbre', 'incertidumbre')}
# término | inglés | sigla | capítulo | expresión, si no es el propio término
ENTRADAS = r'''
alcance | scope | | 1
aumento de alcance sin control | scope creep | | 8
camino crítico | critical path | | 7
coste final estimado | estimate at completion | EAC | 6
coste real | actual cost | AC | 4
cuenta de control | control account | | 2 | cuentas? de control
curva S | S-curve | | 2
desviación al final | variance at completion | VAC | 6 | VAC
duración ganada acumulada | total earned duration | TED | 5
duración ganada del proyecto | earned duration | ED(t) | 5
duración planificada | planned duration | PD | 2
duración planificada acumulada | total planned duration | TPD | 5
esfuerzo continuo | level of effort | LOE | 3
estructura de desglose del trabajo | work breakdown structure | EDT, WBS | 2
factor P | P-factor | P | 7
falta por gastar | estimate to complete | ETC | 6 | ETC
fecha de control | status date | | 4
gestión de la duración ganada | earned duration management | EDM | 5
gestión del valor ganado | earned value management | EVM | 4
hito | milestone | | 3
holgura | float, slack | | 7
colchón | buffer | | 7
índice de control del coste | cost control index | CCoI | 11 | CCoI
índice de control del plazo | schedule control index | SCoI | 11 | SCoI
índice de rendimiento del coste | cost performance index | CPI | 4
índice de rendimiento del cronograma | schedule performance index | SPI | 4
índice de rendimiento de la duración | duration performance index | DPI | 5
índice de rendimiento del cronograma, en tiempo | schedule performance index (time) | SPI(t) | 5 | SPI\(t\)
índice de rendimiento para completar | to-complete performance index | TCPI | 4
línea base | baseline | | 2
línea base de goma | rubber baseline | | 8
paquete de trabajo | work package | | 2 | paquetes? de trabajo
petición de cambio | change request | | 8
presupuesto hasta la conclusión | budget at completion | BAC | 2
previsión | forecast | | 6
programación ganada | earned schedule | ES | 5
reserva de gestión | management reserve | | 2
reserva para contingencias | contingency reserve | | 2
simulación de Monte Carlo | Monte Carlo simulation | | 11
tiempo transcurrido | actual time | AT | 5 | \(AT\)
umbral | threshold | | 7 | umbral
valor ganado | earned value | EV | 4
valor planificado | planned value | PV | 4
variación del coste | cost variance | CV | 4
variación del cronograma | schedule variance | SV | 4
variación del cronograma, en tiempo | schedule variance (time) | SV(t) | 5 | SV\(t\)
'''


def clave(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))


filas, faltan = [], []
for l in ENTRADAS.strip().splitlines():
    es, en, sigla, cap, *expr = [c.strip() for c in l.split('|')]
    archivo, ancla = CAP[int(cap)]
    texto = re.sub(r'\s+', ' ', (RAIZ / f'{archivo}.qmd').read_text(encoding='utf-8'))
    if not re.search(expr[0] if expr else re.escape(es), texto, re.I):
        faltan.append(f'{es} (capítulo {cap})')
    filas.append((clave(es), f'| {es} | *{en}* | {sigla} | [](#sec-{ancla}){{.capitulo}} |'))
if faltan:
    raise SystemExit('glosario: no aparecen en su capítulo: ' + '; '.join(faltan))
salida = ('<!-- Generado por filtros/glosario.py. No lo edites a mano. -->\n\n| Término | Inglés | Sigla | Cap. |\n'
          '|:------------------|:------------------|:-----|:--:|\n' + '\n'.join(f for _, f in sorted(filas)) + '\n')
destino = RAIZ / 'apendices' / '_glosario.md'
destino.parent.mkdir(exist_ok=True)
if not destino.exists() or destino.read_text(encoding='utf-8') != salida:
    destino.write_text(salida, encoding='utf-8', newline='\n')
