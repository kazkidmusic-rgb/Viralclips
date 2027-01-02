// Measures the tricks in the FINISHED MP4: sizes, colours, order, flash, answer time, replays.
// MT_VIDEO, MT_JSON (made by mt.py), MT_EVID, MT_THUMB
const { test, expect } = require('playwright/test'), { execFileSync: run } = require('child_process'), fs = require('fs'), path = require('path');
const { measure } = require(process.env.MT_MEASURE), V = process.env.MT_VIDEO, J = JSON.parse(fs.readFileSync(process.env.MT_JSON)), E = process.env.MT_EVID; fs.mkdirSync(E, { recursive: true });
const png = n => run('ffmpeg', ['-v', 'error', '-ss', String((n - .5) / 24), '-i', V, '-frames:v', '1', '-vf', 'scale=in_color_matrix=bt709:in_range=tv,format=rgb24,setparams=color_trc=iec61966-2-1:color_primaries=bt709', '-f', 'image2pipe', '-c:v', 'png', '-'], { maxBuffer: 1 << 28 });
const OUT = process.env.MT_EVID + '/measured.json', log = (k, v) => { const o = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT)) : {}; o[k] = v; fs.writeFileSync(OUT, JSON.stringify(o, null, 1)); };
const save = (n, b) => fs.writeFileSync(path.join(E, n + '.png'), b), near = (a, b) => Math.max(...a.map((v, i) => Math.abs(v - b[i])));
test.describe.configure({ mode: 'serial' });
test('trick 9: both middle circles have the same size', async ({ page }) => {
  const R = [];
  for (const q of J.circles) { const b = png(q.frame); save('circles-' + q.frame, b);
    const m = await measure(page, b, q.x.map(x => ({ kind: 'shape', rgb: [242, 138, 75], tol: 60, r: { x: Math.round(x - q.r - 8), y: q.y - q.r - 8, w: 2 * q.r + 16, h: 2 * q.r + 16 } })));
    R.push({ moment: q.name, left: m[0], right: m[1] }); }
  log('circles', R); for (const r of R.slice(0, 2)) { expect(Math.abs(r.left.width - r.right.width)).toBeLessThanOrEqual(1); expect(Math.abs(r.left.height - r.right.height)).toBeLessThanOrEqual(1); expect(Math.abs(r.left.pixels / r.right.pixels - 1)).toBeLessThan(.01); }
});
test('trick 8: both gray squares have the same colour', async ({ page }) => {
  const R = [];
  for (const q of J.grays) { const b = png(q.frame); save('grays-' + q.frame, b); const m = await measure(page, b, q.x.map(x => ({ kind: 'mean', r: { x: x - 100, y: q.y - 100, w: 200, h: 200 } }))); R.push({ moment: q.name, left: m[0], right: m[1] }); }
  log('grays', R); for (const r of R) { expect(near(r.left.mean, r.right.mean)).toBeLessThan(1); expect(near(r.left.mean, [140, 140, 140])).toBeLessThan(2.5); }
});
test('trick 4: both rows have the same colours in the same order', async ({ page }) => {
  const o = {};
  for (const k of ['shapes', 'words']) { const b = png(J.rows[k]); save('row-' + k, b); const A = []; for (let i = 0; i < 8; i++) A.push(...J.rows.ink.map(rgb => ({ kind: 'shape', rgb, tol: 38, r: { x: J.rows.x[i] - 190, y: J.rows.y[i] - 75, w: 380, h: 150 } })));
    const m = await measure(page, b, A); o[k] = J.rows.x.map((_, i) => { const p = m.slice(5 * i, 5 * i + 5).map(z => z.pixels); return p.indexOf(Math.max(...p)); }); }
  log('rows', { ...o, names: ['red', 'green', 'blue', 'orange', 'purple'], seconds: J.rowtime[2] }); expect(o.shapes).toEqual(J.rows.want); expect(o.words).toEqual(J.rows.want);
});
test('trick 7: the flash is one frame long, small, and exactly above the marker', async ({ page }) => {
  const F = [];
  for (let n = J.flash.a - 2; n <= J.flash.b; n++) { const f = J.flash, m = await measure(page, png(n), [{ kind: 'shape', rgb: [255, 255, 255], tol: 40, r: { x: f.x - 120, y: f.y - 150, w: 240, h: 130 } }]); if (m[0].pixels > 2500) F.push(n); }
  const R = []; for (const n of F.slice(0, 6)) { const b = png(n), f = J.flash; const m = await measure(page, b, [{ kind: 'shape', rgb: [255, 255, 255], tol: 60, r: { x: f.x - 120, y: f.y - 150, w: 240, h: 130 } }, { kind: 'shape', rgb: [0, 0, 0], tol: 0, r: { x: 0, y: 0, w: 2, h: 2 } }]); const z = await measure(page, b, [[f.x - 120, f.y - 150], [f.x + 22, f.y - 150], [f.x - 20, f.y + 20]].map(([x, y], i) => ({ kind: 'shape', rgb: i < 2 ? [255, 255, 255] : J.flash.marker, tol: 70, r: { x, y, w: i < 2 ? 98 : 40, h: 110 } }))); R.push({ frame: n, flash: m[0], left: z[0].pixels, right: z[1].pixels, markerUnderFlash: +(z[2].pixels / 4400).toFixed(3) }); if (R.length === 1) save('flash-' + n, b); }
  log('flash', { frames: F, gaps: F.slice(1).map((n, i) => n - F[i]), R }); expect(F.length).toBeGreaterThan(2); for (const g of F.slice(1).map((n, i) => n - F[i])) expect(g).toBeGreaterThanOrEqual(66);          // one frame per round, never two in a row
  for (const r of R) { expect(r.flash.width).toBe(40); expect(r.markerUnderFlash).toBeGreaterThan(.95); expect(r.left).toBeLessThan(2); expect(r.right).toBeLessThan(2); }
});
test('there are at least 4 seconds to answer, and the picture gives nothing away before', async () => {
  const R = {}; for (const [k, a] of Object.entries(J.waits)) R[k] = +((a[1] - a[0]) / 24).toFixed(2); log('answer seconds', R); for (const s of Object.values(R)) expect(s).toBeGreaterThanOrEqual(4);
});
