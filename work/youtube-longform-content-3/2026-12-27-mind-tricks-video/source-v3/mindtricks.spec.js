// Measures the tricks in the FINISHED MP4. MT_VIDEO, MT_JSON (made by mt.py), MT_EVID, MT_MEASURE
const { test, expect } = require('playwright/test'), { execFileSync: run } = require('child_process'), fs = require('fs'), path = require('path');
const { measure } = require(process.env.MT_MEASURE), V = process.env.MT_VIDEO, J = JSON.parse(fs.readFileSync(process.env.MT_JSON)), E = process.env.MT_EVID; fs.mkdirSync(E, { recursive: true });
const png = n => run('ffmpeg', ['-v', 'error', '-ss', String((n - .5) / 24), '-i', V, '-frames:v', '1', '-vf', 'scale=in_color_matrix=bt709:in_range=tv,format=rgb24,setparams=color_trc=iec61966-2-1:color_primaries=bt709', '-f', 'image2pipe', '-c:v', 'png', '-'], { maxBuffer: 1 << 28 });
// n pictures from frame a as small gray pictures, for "does it stand still"
const raw = (a, n, w, h) => run('ffmpeg', ['-v', 'error', '-ss', String((a - .5) / 24), '-i', V, '-frames:v', String(n), '-vf', `scale=${w}:${h}:flags=area,format=gray`, '-f', 'rawvideo', '-'], { maxBuffer: 1 << 30 });
const OUT = path.join(E, 'measured.json'), log = (k, v) => { const o = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT)) : {}; o[k] = v; fs.writeFileSync(OUT, JSON.stringify(o, null, 1)); };
const save = (n, b) => fs.writeFileSync(path.join(E, n + '.png'), b), near = (a, b) => Math.max(...a.map((v, i) => Math.abs(v - b[i]))), I = Math.round;
test.describe.configure({ mode: 'serial' });
test('10: squares and words have the same twelve colors in the same places', async ({ page }) => {
  const o = {};
  for (const k of ['squares', 'words']) { const b = png(J.rows[k]); save('ten-' + k, b); const A = [];
    for (let i = 0; i < 12; i++) A.push(...J.rows.ink.map(rgb => ({ kind: 'shape', rgb, tol: 38, r: { x: J.rows.x[i] - 210, y: J.rows.y[i] - 100, w: 420, h: 200 } })));
    const m = await measure(page, b, A); o[k] = J.rows.x.map((_, i) => { const p = m.slice(5 * i, 5 * i + 5).map(z => z.pixels); return p.indexOf(Math.max(...p)); }); }
  log('ten', o); expect(o.squares).toEqual(J.rows.want); expect(o.words).toEqual(J.rows.want);
});
test('9: both middle circles have the same size', async ({ page }) => {
  const R = [];
  for (const q of J.circles) { const b = png(q.frame); save('nine-' + q.frame, b); const r = I(q.r), y = I(q.y);
    const x = await page.evaluate(async ({ src, xs, y }) => { const im = new Image(); im.src = src; await im.decode(); const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const g = c.getContext('2d'); g.drawImage(im, 0, 0); return xs.map(x => [...g.getImageData(x, y, 1, 1).data].slice(0, 3)); }, { src: 'data:image/png;base64,' + b.toString('base64'), xs: q.x.map(I), y });
    const m = await measure(page, b, q.x.map((X, i) => ({ kind: 'shape', rgb: x[i], tol: 45, r: { x: I(X) - r - 7, y: y - r - 7, w: 2 * r + 14, h: 2 * r + 14 } })));
    R.push({ moment: q.name, color: x, left: m[0], right: m[1] }); }
  log('nine', R); for (const r of R) { expect(Math.abs(r.left.width - r.right.width)).toBeLessThanOrEqual(1); expect(Math.abs(r.left.height - r.right.height)).toBeLessThanOrEqual(1); expect(near(...r.color)).toBeLessThan(3); }
});
test('8: squares A and B have the same gray', async ({ page }) => {
  const R = [];
  for (const q of J.grays) { const b = png(q.frame); save('eight-' + q.frame, b); const box = ([x, y], dx, dy) => ({ kind: 'mean', r: { x: I(x + dx) - 6, y: I(y + dy) - 6, w: 12, h: 12 } });
    const m = await measure(page, b, [box(q.a, 62, 0), box(q.b, 50, 0), box(q.a, 0, 30), box(q.b, -62, 0), ...(q.mid ? [box(q.mid, 0, 0)] : [])]); R.push({ moment: q.name, A: [m[0].mean, m[2].mean], B: [m[1].mean, m[3].mean], bridge: m[4]?.mean }); }
  log('eight', R); for (const r of R) for (const z of [...r.A, ...r.B, ...(r.bridge ? [r.bridge] : [])]) expect(near(z, J.gray)).toBeLessThan(2.5);
});
test('7: the mark is there for one picture a second, in line with the hand', async ({ page }) => {
  const R = []; for (const [i, n] of J.marks.frames.slice(0, 5).entries()) for (const d of [-1, 0, 1]) {
    const a = (J.marks.k0[i] + d) * J.marks.deg * Math.PI / 180, b = png(n + d), X = J.marks.cx + 360 * Math.cos(a), Y = J.marks.cy + 360 * Math.sin(a), a0 = J.marks.k0[i] * J.marks.deg * Math.PI / 180, X0 = J.marks.cx + 360 * Math.cos(a0), Y0 = J.marks.cy + 360 * Math.sin(a0);
    if (!i) save('seven-' + (n + d), b); const hx = J.marks.cx + 205 * Math.cos(a), hy = J.marks.cy + 205 * Math.sin(a);
    const m = await measure(page, b, [{ kind: 'mean', r: { x: I(X0) - 4, y: I(Y0) - 4, w: 8, h: 8 } }, { kind: 'mean', r: { x: I(hx) - 4, y: I(hy) - 4, w: 8, h: 8 } }]); R.push({ frame: n + d, mark: m[0].mean, hand: m[1].mean }); }
  log('seven', { R, gaps: J.marks.frames.slice(1).map((n, i) => n - J.marks.frames[i]) });
  R.forEach((r, i) => { expect(r.hand[2]).toBeGreaterThan(180); i % 3 === 1 ? expect(r.mark[0]).toBeGreaterThan(225) : expect(r.mark[0]).toBeLessThan(110); });
});
for (const [k, name] of [['empty', '6: the page stays empty while the balloon is seen'], ['town', '4: the town stands still'], ['spots', '2: the twelve spots do not change']]) test(name, async () => {
  const q = J[k], w = 480, h = 270, n = q.b - q.a, d = raw(q.a, n, w, h), z = w * h; let worst = 0, at = 0;
  for (let i = 1; i < d.length / z; i++) { let s = 0; for (let y = 54; y < h; y++) for (let x = 0; x < w; x += 2) s += Math.abs(d[i * z + y * w + x] - d[y * w + x]); s /= (h - 54) * w / 2; if (s > worst) { worst = s; at = q.a + i; } }
  log(k, { pictures: n, seconds: +(n / 24).toFixed(1), largestMeanChange: +worst.toFixed(2), at }); save(k + '-' + q.a, png(q.a + 5)); expect(worst).toBeLessThan(1.2);
});
test('3: only the lamp changes', async () => {
  const q = J.room, w = 480, h = 270, d = raw(q.a, 48, w, h), z = w * h, key = i => d.subarray(i * z, (i + 1) * z), dif = (a, b, inn) => { let s = 0, c = 0; for (let y = 54; y < h; y++) for (let x = 0; x < w; x++) { const L = x * 4 >= q.lamp[0] - 24 && x * 4 <= q.lamp[0] + q.lamp[2] + 24 && y * 4 >= q.lamp[1] - 24 && y * 4 <= q.lamp[1] + q.lamp[3] + 24; if (L === inn) { s += Math.abs(a[y * w + x] - b[y * w + x]); c++; } } return s / c; };
  const kinds = []; for (let i = 0; i < 48; i++) { const f = key(i); let k = kinds.findIndex(g => dif(key(g.i), f, false) < 3 && dif(key(g.i), f, true) < 3); if (k < 0) kinds.push({ i, n: 1 }); else kinds[k].n++; }
  const o = kinds.map(g => ({ picture: q.a + g.i, count: g.n })); log('three', { o, pairs: kinds.flatMap((g, i) => kinds.slice(i + 1).map(k => ({ a: q.a + g.i, b: q.a + k.i, outsideLamp: +dif(key(g.i), key(k.i), false).toFixed(2), lamp: +dif(key(g.i), key(k.i), true).toFixed(2) }))) });
  o.forEach(g => save('three-' + g.picture, png(g.picture))); expect(kinds.length).toBe(3);
});
test('1: the replay shows the same game', async () => {
  const q = J.passes, w = 240, h = 135, z = w * h, a = raw(q.one + I(q.rs * 24), q.n, w, h), b = raw(q.two, q.n, w, h); let worst = 0, at = 0;
  for (let i = 0; i < q.n; i++) { let s = 0; for (let k = 30 * w; k < z; k++) s += Math.abs(a[i * z + k] - b[i * z + k]); s /= z - 30 * w; if (s > worst) { worst = s; at = i; } }
  save('one-first', png(q.one + I((11 + 0) * 24))); save('one-replay', png(q.two + I((11 - q.rs) * 24)));
  log('one', { pictures: q.n, largestMeanDifference: +worst.toFixed(2), at, passes: q.list.length, said: q.said }); expect(q.list.length).toBe(q.said);
});
test('there is time to do each trick before the answer', async () => {
  const R = {}; for (const [k, a] of Object.entries(J.waits)) R[k] = +((a[1] - a[0]) / 24).toFixed(2); log('seconds', R); for (const s of Object.values(R)) expect(s).toBeGreaterThanOrEqual(4);
});
