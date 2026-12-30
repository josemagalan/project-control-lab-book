#!/usr/bin/env node
'use strict';
// Comprueba el libro ya generado (_book/): enlaces y anclas internos, identificadores, referencias sin
// resolver y textos alternativos. Solo usa Node y no necesita conexión.
const fs = require('node:fs');
const path = require('node:path');
const repo = path.resolve(__dirname, '..');
const site = path.join(repo, '_book');
const errors = [];
const cache = new Map();
function read(file) {
  if (!cache.has(file)) {
    const html = fs.readFileSync(file, 'utf8');
    const list = [...html.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]);
    cache.set(file, { html, ids: new Set(list), repeated: list.filter((id, i) => list.indexOf(id) !== i) });
  }
  return cache.get(file);
}
const pages = fs.readdirSync(repo).filter((n) => /^[^_].*\.qmd$/.test(n) && n !== 'indice.qmd').map((n) => n.replace(/\.qmd$/, '.html'));
let links = 0;
for (const name of pages) {
  const file = path.join(site, name);
  if (!fs.existsSync(file)) { errors.push(`falta ${name}`); continue; }
  const { html, repeated } = read(file);
  if (repeated.length) errors.push(`${name}: identificadores duplicados: ${repeated.join(', ')}`);
  if (/quarto-unresolved-ref|>\?\?<|katex-error|\?@(?:sec|fig|tbl)-/.test(html)) errors.push(`${name}: referencia sin resolver`);
  for (const [, , raw] of html.matchAll(/<(a|img|script|link)\b[^>]*?\b(?:href|src)="([^"]+)"/g)) {
    if (/^(?:[a-z]+:|\/\/|\/)/i.test(raw)) continue;
    links++;
    const url = new URL(raw.replace(/&amp;/g, '&'), `https://libro.invalid/${name}`);
    const target = decodeURIComponent(url.pathname.slice(1)) || 'index.html';
    const dest = path.join(site, target);
    if (!fs.existsSync(dest)) { errors.push(`${name}: falta ${raw}`); continue; }
    if (url.hash && target.endsWith('.html') && !read(dest).ids.has(decodeURIComponent(url.hash.slice(1)))) errors.push(`${name}: ancla ausente ${raw}`);
  }
  const main = (html.match(/<main\b[\s\S]*?<\/main>/) || [''])[0];
  for (const [img] of main.matchAll(/<img\b[^>]*>/g)) {
    if (!/\balt="/.test(img) || (/\balt=""/.test(img) && !/orcid/i.test(img) && !/\ssrc="data:/.test(img))) errors.push(`${name}: imagen sin texto alternativo: ${img.slice(0, 90)}`);
  }
}
// Redirecciones de los códigos QR del PDF: una por clave de qr/claves.json, y ninguna más.
const { claves } = JSON.parse(fs.readFileSync(path.join(repo, 'qr', 'claves.json'), 'utf8')).es;
const dirQr = path.join(site, 'a');
const publicadas = fs.existsSync(dirQr) ? fs.readdirSync(dirQr).sort() : [];
if (JSON.stringify(publicadas) !== JSON.stringify(Object.keys(claves).sort())) errors.push('a/: las redirecciones QR no son las de qr/claves.json');
else for (const k of publicadas) if (!fs.readFileSync(path.join(dirQr, k, 'index.html'), 'utf8').includes(`location.replace(${JSON.stringify(claves[k])})`)) errors.push(`a/${k}: destino distinto del registrado`);
console.log(`${publicadas.length} redirecciones QR`);
console.log(`${pages.length} páginas, ${links} enlaces y recursos internos, ${errors.length} errores`);
if (errors.length) { console.error(errors.join('\n')); process.exit(1); }
