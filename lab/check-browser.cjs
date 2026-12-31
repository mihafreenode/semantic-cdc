// SPDX-License-Identifier: Apache-2.0
// Cold-start check. Use the same environment again for the actual journey.
const path = require('node:path')
const fs = require('node:fs')
const { chromium } = require('playwright')

async function check() {
  const folder = process.env.PLAYWRIGHT_BROWSERS_PATH
  const channel = process.env.LAB_BROWSER || undefined
  if ((channel && channel !== 'chromium') || !folder || !path.isAbsolute(folder)) {
    throw Error('Use the downloaded browser and set an absolute PLAYWRIGHT_BROWSERS_PATH')
  }
  const root = fs.realpathSync(folder)
  const relative = path.relative(root, fs.realpathSync(chromium.executablePath()))
  if (!relative || relative.startsWith('..') || path.isAbsolute(relative)) {
    throw Error('Playwright resolved Chromium outside the selected directory')
  }
  const browser = await chromium.launch({ headless: true, channel })
  try {
    const page = await browser.newPage()
    await page.setContent('<title>Workshop</title>')
    if (await page.title() !== 'Workshop') throw Error('Local page check failed')
    console.log('Playwright', require('playwright/package.json').version,
      'Chromium', browser.version(), channel || 'default headless shell', 'installation', relative.split(path.sep)[0])
  } finally {
    await browser.close()
  }
}
check().catch(error => {
  console.error(error.message)
  process.exitCode = 1
})