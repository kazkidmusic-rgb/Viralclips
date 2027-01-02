// Measures pixels of a PNG inside the browser (a data URL, so nothing is fetched). Regions are {x,y,w,h}.
exports.measure = (page, png, jobs) => page.evaluate(async ({ src, jobs }) => {
  const im = new Image(); im.src = src; await im.decode();
  const c = document.createElement('canvas'); c.width = im.width; c.height = im.height;
  const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(im, 0, 0);
  return jobs.map(({ kind, r, rgb, tol = 40 }) => {
    const d = x.getImageData(r.x, r.y, r.w, r.h).data, n = r.w * r.h;
    if (kind === 'shape') {                       // all pixels of one colour: size, width, height
      let k = 0, x0 = 1e9, x1 = -1, y0 = 1e9, y1 = -1;
      for (let i = 0; i < n; i++) {
        if ([0, 1, 2].every(j => Math.abs(d[4 * i + j] - rgb[j]) <= tol)) {
          k++; const X = i % r.w, Y = (i / r.w) | 0;
          x0 = Math.min(x0, X); x1 = Math.max(x1, X); y0 = Math.min(y0, Y); y1 = Math.max(y1, Y);
        }
      }
      return { pixels: k, width: x1 - x0 + 1, height: y1 - y0 + 1 };
    }
    const m = [0, 1, 2].map(j => { let s = 0, lo = 255, hi = 0; for (let i = 0; i < n; i++) { const v = d[4 * i + j]; s += v; lo = Math.min(lo, v); hi = Math.max(hi, v); } return { mean: +(s / n).toFixed(2), lo, hi }; });
    return { mean: m.map(q => q.mean), lo: m.map(q => q.lo), hi: m.map(q => q.hi) };
  });
}, { src: 'data:image/png;base64,' + png.toString('base64'), jobs });
