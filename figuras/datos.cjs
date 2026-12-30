// Exporta los datos de las figuras 2 a 8 desde la herramienta. Uso, desde figuras/: node datos.cjs ../../project-control-lab
const path = require('path'); const fs = require('fs');
const R = path.resolve(process.argv[2] || '../../project-control-lab');
const E = require(`${R}/js/core/engine.js`); const X = require(`${R}/js/core/examples.js`);
const P = require(`${R}/js/core/project.js`); const N = require(`${R}/js/core/network.js`);
const serie = (id, T) => Array.from({ length: T }, (_, i) => { const m = E.metricsAt(X.byId(id), i + 1); return { t: i + 1, PV: m.PV, EV: m.EV, AC: m.AC, CPI: m.CPI, SPI: m.SPI, SPIt: m.SPIt, plan: m.durationEAC.es.pf1, ritmo: m.durationEAC.es.spi }; });
const nave = P.fromExample('nave').activities;
const curva = (m) => { const a = N.curve(N.toActivities(nave, m)); return a; };
fs.writeFileSync(path.join(__dirname, 'datos.json'), JSON.stringify({ nave: serie('nave', 11), late: serie('late', 13), early: curva('early'), tarde: curva('late') }, null, 1));
