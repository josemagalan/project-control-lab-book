"""Prepara las imágenes de terceros a partir de los originales de Wikimedia Commons (figuras/imagenes.md).

Uso: python3 imagenes.py CARPETA_CON_LOS_ORIGINALES (con los nombres de ORIGINALES). Necesita Pillow.
Comprueba que cada original es el publicado (SHA-1 de Commons) y escribe aquí la versión del libro.
"""
import hashlib
import os
import sys
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
# original: (SHA-1 de Commons, archivo del libro, recorte (izq, arriba, der, abajo) o None, ancho en píxeles)
ORIGINALES = {
    'ford.jpg': ('8c256b4790b02f2c99215f04730b867070a9b04a', '01-ford-1913.jpg', (14, 22, 1522, 1206), 900),
    'minuteman.jpg': ('b49f039f92fb92e7964cdc288d560afca61a7232', '01-minuteman.jpg', None, 620),
}


def main(carpeta):
    for nombre, (sha, destino, recorte, ancho) in ORIGINALES.items():
        ruta = os.path.join(carpeta, nombre)
        if not os.path.exists(ruta):
            print('falta', nombre); continue
        with open(ruta, 'rb') as f:
            real = hashlib.sha1(f.read()).hexdigest()
        if real != sha:
            raise SystemExit(f'{nombre}: el SHA-1 es {real}, no {sha}')
        im = Image.open(ruta)
        im = im.convert('L' if im.mode in ('L', 'I;16') else 'RGB')
        if recorte:
            im = im.crop(recorte)
        im = im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS)
        im.save(os.path.join(AQUI, destino), quality=84, optimize=True, progressive=True)
        print(destino, im.size, os.path.getsize(os.path.join(AQUI, destino)))


if __name__ == '__main__':
    main(sys.argv[1])
