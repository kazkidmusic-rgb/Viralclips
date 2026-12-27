// Checks one finished video folder. Run with:
//   QA_DIR=<folder with thumbnail-v1.jpg and video-v4.mp4>  QA_BOXES=<json files from label_boxes.py, comma separated>  QA_EVID=<folder for the pictures and report>
// The boxes come from the drawing code; the opening adds 78 frames to the finished video.
const { test, expect } = require('playwright/test'), { execFileSync } = require('child_process'), fs = require('fs'), path = require('path');
const DIR = process.env.QA_DIR, EV = process.env.QA_EVID, OFF = +(process.env.QA_OFFSET || 78);
test.skip(!DIR, 'QA_DIR is not set'); if (EV) fs.mkdirSync(EV, { recursive: true });
const find = re => path.join(DIR, fs.readdirSync(DIR).filter(f => re.test(f)).sort().pop());
const uri = (f, t) => `data:image/${t};base64,` + fs.readFileSync(f).toString('base64');
const LOGO = { x: 1652, y: 3, w: 193, h: 150 }, MX = 48, MY = 27;            // margins: 2.5% of the picture

// the real length of the video, so that the mock-up is right
const dur = () => { const v = find(/^video.*\.mp4$/), s = Math.round(+require('child_process').execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', v])); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`; };

test('thumbnail: right size, and a picture at phone size', async ({ page }) => {
  const f = find(/^thumbnail.*\.jpg$/), src = uri(f, 'jpeg'); expect(fs.statSync(f).size).toBeLessThan(2e6);
  await page.setViewportSize({ width: 390, height: 470 });
  await page.setContent(`<body style="margin:0;font:14px sans-serif;background:#fff"><div style="position:relative"><img id=a src="${src}" width=390 style="display:block"><b style="position:absolute;right:8px;bottom:8px;background:#000c;color:#fff;padding:1px 5px;border-radius:4px;font-size:12px">${dur()}</b></div>
    <p style="margin:8px">Home page, full width</p><div style="position:relative;width:168px;margin:8px"><img src="${src}" width=168 style="display:block;border-radius:8px"><b style="position:absolute;right:4px;bottom:4px;background:#000c;color:#fff;padding:1px 4px;border-radius:4px;font-size:11px">${dur()}</b></div><p style="margin:8px">Suggested video, small</p>`);
  const s = await page.evaluate(async () => { await a.decode(); return [a.naturalWidth, a.naturalHeight]; }); expect(s[0]).toBeGreaterThanOrEqual(1280); expect(s[0] / s[1]).toBeCloseTo(16 / 9, 2);
  if (EV) await page.screenshot({ path: path.join(EV, 'thumbnail-phone.png') });
});

test('video: text stays off the logo and inside the margins', async ({ page }) => {
  const by = {}; for (const f of process.env.QA_BOXES.split(',')) for (const [k, t, n, x, y, w, h] of JSON.parse(fs.readFileSync(f))) (by[k + '|' + t] ??= []).push({ n, x, y, w, h });
  const bad = []; let texts = 0;
  for (const [key, all] of Object.entries(by)) {
    const v = all.sort((a, b) => a.n - b.n).filter(b => b.x + b.w > 0 && b.x < 1920 && b.y + b.h > 0 && b.y < 1080).filter((b, i, all) => [all[i - 1], all[i + 1]].some(o => o && Math.abs(o.n - b.n) <= 12 && Math.hypot(o.x - b.x, o.y - b.y) < 40));   // out of the picture, or sliding in or out: does not count
    if (!v.length) continue; texts++;
    const l = v.filter(b => b.x < LOGO.x + LOGO.w && b.x + b.w > LOGO.x && b.y < LOGO.y + LOGO.h && b.y + b.h > LOGO.y), m = v.filter(b => b.x < MX || b.x + b.w > 1920 - MX || b.y < MY || b.y + b.h > 1080 - MY);
    for (const [why, q] of [['logo', l], ['margin', m]]) if (q.length) { const worst = q[q.length >> 1]; bad.push({ why, text: key.split('|')[1], from: +((q[0].n + OFF) / 24).toFixed(1), to: +((q.at(-1).n + OFF) / 24).toFixed(1), box: worst }); }
  }
  console.log(texts, 'texts checked,', bad.length, 'to look at'); bad.forEach(b => console.log(JSON.stringify(b)));
  if (EV) { fs.writeFileSync(path.join(EV, 'text-report.json'), JSON.stringify({ texts, bad }, null, 1));
    const v = find(/^video.*\.mp4$/); await page.setViewportSize({ width: 960, height: 540 });
    for (const [i, b] of bad.entries()) { const png = execFileSync('ffmpeg', ['-v', 'error', '-ss', String((b.box.n + OFF) / 24), '-i', v, '-frames:v', '1', '-f', 'image2pipe', '-c:v', 'png', '-'], { maxBuffer: 1 << 27 });
      const r = (q, c) => `<div style="position:absolute;left:${q.x / 2}px;top:${q.y / 2}px;width:${q.w / 2}px;height:${q.h / 2}px;outline:2px solid ${c}"></div>`;
      await page.setContent(`<body style="margin:0"><img src="data:image/png;base64,${png.toString('base64')}" width=960>${r(b.box, 'red')}${r(LOGO, '#0a0')}${r({ x: MX, y: MY, w: 1920 - 2 * MX, h: 1080 - 2 * MY }, '#fff8')}`);
      await page.screenshot({ path: path.join(EV, `text-${i + 1}.jpg`), type: 'jpeg', quality: 82 }); } }
  expect(bad.filter(b => b.why === 'logo'), 'text in the logo area').toEqual([]); expect.soft(bad, 'text outside the margins').toEqual([]);
});
