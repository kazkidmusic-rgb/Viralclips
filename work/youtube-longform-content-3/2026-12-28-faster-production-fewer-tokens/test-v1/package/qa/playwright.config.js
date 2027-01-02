// Run: PW_OUT=<empty folder> playwright test -c <this folder>   (uses the Playwright and Chromium already in the workspace)
module.exports = {
  testDir: __dirname, workers: 1, timeout: 180000, reporter: [['list']],
  outputDir: process.env.PW_OUT || '/tmp/pw-out',
  snapshotPathTemplate: '{testDir}/snapshots/{arg}{ext}',
  expect: { toHaveScreenshot: { maxDiffPixels: 60 } },
  use: { viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1, trace: 'off', offline: true },
};
