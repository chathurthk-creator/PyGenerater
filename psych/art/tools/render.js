// render.js in.svg out.png [scale] — rasterise an SVG with the preinstalled Chromium
const {chromium} = require('playwright');
const fs = require('fs');
(async () => {
  const [inp, out, sc, transp] = process.argv.slice(2);
  const svg = fs.readFileSync(inp, 'utf8');
  const m = svg.match(/viewBox="([\d.\- ]+)"/); const [, , w, h] = m[1].split(/\s+/).map(Number);
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: Math.round(w), height: Math.round(h)}, deviceScaleFactor: Number(sc || 1)});
  await p.setContent(`<html><body style="margin:0;background:transparent">${svg.replace(/<\?xml[^>]*>/, '')}</body></html>`);
  await p.screenshot({path: out, clip: {x: 0, y: 0, width: w, height: h}, omitBackground: transp === 'transparent'}); await b.close();
})();
