# Códigos QR del PDF

El PDF lleva un código QR junto a cada enlace que abre el portal en un estado concreto. Cada código contiene una dirección corta, y la web la redirige al portal:

`https://josemagalan.github.io/project-control-lab-book/a/<clave>`

La clave es el número de la sección (o del capítulo, para los enlaces fuera de una sección numerada) seguido de una letra: `4.2a`, `4.2b`, `4a`. Se omiten la i, la l y la o, que en papel se confunden con 1 y 0.

## Registro

`claves.json` guarda el destino de cada clave. Desde que se publique el primer PDF:

- **Una clave no se borra ni cambia de destino**, aunque el enlace desaparezca del libro: puede haber ejemplares impresos con ella.
- Un enlace que sigue en la misma sección conserva su clave. Uno nuevo recibe la primera letra libre.
- Si el portal cambia sus direcciones, se corrige aquí el destino. Es la única excepción.

`pdf/generar.py` se detiene si encuentra claves sin registrar; con `--registrar-qr` las añade.

## Redirecciones

`filtros/qr.py`, en el `post-render` de Quarto, escribe una página por clave en `a/<clave>/`. `comprobaciones/html.cjs` comprueba que están todas y que llevan a su destino. La web con las redirecciones tiene que estar publicada antes que el PDF.
