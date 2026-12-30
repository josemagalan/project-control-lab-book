# Edición en PDF de «Control integrado de proyectos a la vista»

Estos guiones generan el PDF del libro a partir de las mismas fuentes que la web. No modifican ningún `.qmd`: Quarto produce el HTML del libro y las adaptaciones de impresión se hacen después, en una copia temporal del DOM.

## Qué hace

1. `preparar.py` ejecuta `quarto render` y registra la versión, el DOI, el commit y los autores leídos de `_quarto.yml`. Calcula además los puntos de corte de palabra con Pyphen (español, tres letras a cada lado).
2. `libro.cjs` y `adaptar.cjs` reúnen los capítulos en un documento único, con portada, créditos, índice con páginas, «Cómo leer» adaptado, índice de actividades y avisos. Abren los desplegables y trasladan las soluciones de los ejercicios al final de cada capítulo, con enlaces de ida y vuelta. Después imprimen el documento en Chromium con `impresion.css` y `textos-impresion.json`; hacen dos pasadas para numerar el índice.
3. `posproceso.py` añade folios, cabeceras, marcadores, etiquetas de página y metadatos.
4. `verificar.py` comprueba:
   - los enlaces internos y externos, los enlaces a las aplicaciones, los pares ida/vuelta y los marcadores;
   - el índice, las fuentes incrustadas y los metadatos, incluido el DOI;
   - que la web conserva las soluciones plegadas y que el commit no tiene cambios.

   Termina con error si algo falla y deja el informe en `TRABAJO/resultado.json`.

`ajustes.json` guarda los parámetros de paginación:

- las fracciones de página por debajo de las cuales una caja no se parte;
- las cajas que se mantienen completas;
- los altos máximos de figuras concretas.

Si cambia el contenido de un capítulo, conviene revisar esos valores con las hojas de contacto (`--contactos`, o `contactos.py` y `huecos.py`).

## Requisitos

- [Quarto](https://quarto.org) 1.10.19, la versión que usa la publicación web.
- Python 3.10 o posterior, con los paquetes de `requisitos.txt` (`pip install -r pdf/requisitos.txt`).
- Node 18 o posterior y Playwright. Si no está en `comprobaciones/node_modules`, `PLAYWRIGHT_MODULE` dice dónde está.
- Chrome o Chromium. Por defecto se usa el de Playwright; `--chrome` indica otro.
- Opcional: Poppler (`pdffonts`, `pdftotext`, `pdftoppm`). Acelera la verificación y hace falta para las hojas de contacto.

La tipografía del PDF, Noto Sans, va incluida en `fuentes/` (SIL Open Font License 1.1, `fuentes/OFL-NotoSans.txt`) y se incrusta en el PDF. Las figuras SVG declaran la fuente del sistema, de modo que en otro sistema operativo su texto puede cambiar ligeramente y, con él, algún salto de página.

## Uso

Desde una copia limpia del commit que se quiere imprimir (por ejemplo, un `git clone` de la etiqueta):

```bash
python pdf/generar.py ../trabajo-pdf ../control-integrado-de-proyectos-a-la-vista.pdf --contactos
```

En Windows, con un Quarto que no esté en el PATH:

```powershell
python pdf\generar.py ..\trabajo-pdf ..\control-integrado-de-proyectos-a-la-vista.pdf --quarto C:\ruta\quarto.exe --chrome "C:\Program Files\Google\Chrome\Application\chrome.exe"
```

El guion crea en `TRABAJO/bin` un `python3` que apunta al Python con el que se ejecuta, porque los filtros de Quarto llaman a ese nombre.

Los créditos del PDF indican la versión, la fecha de revisión, el commit de origen y la fecha de generación. Una copia con cambios sin confirmar no supera `verificar.py`.

## Códigos QR

`adaptar.cjs` añade un código QR junto a cada enlace al portal y `qr.py` (segno) genera las imágenes. Las claves y sus destinos están en [`qr/claves.json`](../qr/claves.json), que también usa la web para publicar las redirecciones (`filtros/qr.py`); las reglas, en [`qr/LEEME.md`](../qr/LEEME.md). Si el libro tiene enlaces nuevos, el generador se detiene: `--registrar-qr` los añade al registro, que hay que confirmar con un commit antes de generar el PDF definitivo.

## Origen y estado

El generador viene del de *Proyectos a la vista* (repositorio `project-network-lab-book`, carpeta `pdf/`), que a su vez viene del de *Evolución a la vista*. Mientras el libro sea un borrador, `ajustes.json` → `borrador` imprime un aviso en los créditos. Para la versión 1.0 hay que quitarlo y declarar los DOI en `_quarto.yml` (`libro-doi`, `libro-doi-concepto`, `portal-doi`). La opción `--edicion en` está prevista para la edición inglesa, que todavía no existe.
