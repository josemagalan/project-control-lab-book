// Capturas del portal para la segunda parte. Uso: node figuras/12-capturas.cjs ../project-control-lab  (necesita Playwright)
const path = require('path'); const { chromium } = require('playwright');
const U = `file://${path.resolve(process.argv[2] || '../project-control-lab')}/index.html#lang=es&v=`;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 680 }, deviceScaleFactor: 1.5, colorScheme: 'light' });
  const foto = async (nombre, v, antes) => { await p.goto(U + v); await p.waitForTimeout(300); if (antes) await antes(); await p.screenshot({ path: path.join(__dirname, nombre) }); };
  await foto('12-portada.png', 'home');
  await foto('13-examen.png', 'exam&s=31&n=2&q=3');
  await foto('12-proyector.png', 'evm&p=late&at=7', async () => { await p.click('[data-projector]'); await p.waitForTimeout(600); });
  await b.close();
})();
