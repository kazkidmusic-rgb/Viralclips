const { test, expect } = require('playwright/test'), { measure } = require('./measure'), { execFileSync } = require('child_process'), fs = require('fs'), path = require('path');
const url = q => 'file://' + path.join(__dirname, 'demo.html') + (q ? '?' + q : '');
const LOGO = { x: 1640, y: 0, w: 280, h: 165 }, L = { x: 410, y: 390, w: 180, h: 180 }, Rr = { x: 1210, y: 390, w: 180, h: 180 }, G1 = { x: 715, y: 875, w: 110, h: 110 }, G2 = { x: 1095, y: 875, w: 110, h: 110 };
const jobs = [{ kind: 'shape', r: L, rgb: [242, 140, 40] }, { kind: 'shape', r: Rr, rgb: [242, 140, 40] }, { kind: 'colour', r: G1 }, { kind: 'colour', r: G2 }];
const hit = (a, b) => a.x < b.x + b.w && b.x < a.x + a.w && a.y < b.y + b.h && b.y < a.y + a.h;
const look = async (page, q) => { await page.goto(url(q)); return measure(page, await page.screenshot(), jobs); };

test('screenshot: question and answer look like the reference pictures', async ({ page }) => {
  await page.goto(url()); await expect(page).toHaveScreenshot('demo-question.png');
  await page.evaluate(() => seek(5)); await expect(page).toHaveScreenshot('demo-answer.png');
});
test('circles are the same size and greys the same colour', async ({ page }) => {
  const [a, b, c, d] = await look(page); console.log(JSON.stringify({ left: a, right: b, grey1: c.mean, grey2: d.mean }));
  expect(a.pixels).toBeGreaterThan(19000); expect(b).toEqual(a); expect(c.lo).toEqual(c.hi); expect(d).toEqual(c);
});
test('text stays off the logo and inside the margins', async ({ page }) => {
  for (const t of [0, 5]) { await page.goto(url()); const B = await page.evaluate(t => { seek(t); return labelBoxes(); }, t);
    expect(B.length).toBe(1); for (const b of B) { expect(hit(b, LOGO)).toBe(false); expect(b.x).toBeGreaterThan(48); expect(b.x + b.w).toBeLessThan(1872); expect(b.y).toBeGreaterThan(27); expect(b.y + b.h).toBeLessThan(1053); } }
});
test('the question stays up for 4 seconds before the answer', async ({ page }) => {
  await page.clock.install({ time: 0 }); await page.goto(url('play')); const s = () => page.evaluate(() => document.body.dataset.state);
  await page.clock.runFor(3900); expect(await s()).toBe('question'); await page.clock.runFor(200); expect(await s()).toBe('answer');
});
test('faulty versions are caught: size, colour, time and logo', async ({ page }) => {
  let m = await look(page, 'wrong=size'); expect(m[1].width).toBeGreaterThan(m[0].width);
  m = await look(page, 'wrong=colour'); expect(m[3].mean).not.toEqual(m[2].mean);
  await page.goto(url('wrong=logo')); expect((await page.evaluate(() => labelBoxes())).some(b => hit(b, LOGO))).toBe(true);
  await page.goto(url('wrong=time')); expect(await page.evaluate(() => { seek(2); return document.body.dataset.state; })).toBe('answer');
});
// The browser is exact, but viewers see the compressed video: measure that one too.
for (const w of ['', 'size', 'colour']) test('finished video: ' + (w ? 'faulty ' + w + ' is caught' : 'sizes, greys and reveal are right'), async ({ page }, info) => {
  const d = info.outputPath('f'); fs.mkdirSync(d, { recursive: true }); await page.goto(url(w && 'wrong=' + w));
  const shot = {}; for (let n = 0; n < 144; n++) { const k = n < 96 ? 'q' : 'a'; if (!shot[k]) { await page.evaluate(t => seek(t), n / 24); shot[k] = await page.screenshot(); } fs.writeFileSync(path.join(d, String(n).padStart(4, '0') + '.png'), shot[k]); }
  const v = info.outputPath('demo.mp4'), ff = (...a) => execFileSync('ffmpeg', ['-v', 'error', '-y', ...a], { maxBuffer: 1 << 28 });
  ff('-framerate', '24', '-i', d + '/%04d.png', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', v);
  const frame = n => ff('-i', v, '-vf', `select=eq(n\\,${n})`, '-frames:v', '1', '-f', 'image2pipe', '-c:v', 'png', '-');
  const M = await measure(page, frame(60), jobs), dw = Math.abs(M[0].width - M[1].width), dg = Math.max(...M[2].mean.map((x, i) => Math.abs(x - M[3].mean[i])));
  console.log(w || 'correct', 'difference in width', dw, 'px, in grey', dg.toFixed(2), 'of 255');
  if (w === 'size') return expect(dw).toBeGreaterThan(2); if (w === 'colour') return expect(dg).toBeGreaterThan(2);
  expect(dw).toBeLessThanOrEqual(1); expect(dg).toBeLessThanOrEqual(1);
  const ring = [{ kind: 'shape', r: { x: 160, y: 140, w: 680, h: 680 }, rgb: [91, 108, 176] }];     // the surrounding circles disappear at the answer
  const on = []; for (const n of [94, 95, 96, 97]) on.push((await measure(page, frame(n), ring))[0].pixels > 1000);
  expect(on).toEqual([true, true, false, false]);                                                     // reveal at frame 96 = 4.0 s
});
