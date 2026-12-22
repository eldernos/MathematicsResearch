// Optional browser smoke test. Pass a generated site directory and install playwright-core.
const {chromium} = require('playwright-core');
const assert = require('node:assert/strict');
const {resolve} = require('node:path');
const {pathToFileURL} = require('node:url');

(async () => {
  const url = pathToFileURL(resolve(process.argv[2], 'reader/index.html')).href;
  const browser = await chromium.launch({executablePath: process.env.CHROMIUM});
  try {
    for (const javaScriptEnabled of [true, false]) {
      const page = await browser.newPage({javaScriptEnabled, viewport: {width: 320, height: 720}, offline: true});
      const errors = [];
      page.on('pageerror', e => errors.push(e.message));
      async function fits() {
        assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), page.url());
      }
      await page.goto(url);
      await fits();
      if (javaScriptEnabled) {
        const list = page.locator('#reader-list li');
        assert.equal(await list.count(), 30);
        await page.locator('#reader-more').press('Enter');
        assert.equal(await list.count(), 60);
        assert.equal(await page.locator(':focus').textContent(), await list.nth(30).locator('h2 a').textContent());
        const q = page.locator('#reader [name=q]');
        await q.fill('π');
        assert.ok(await list.count());
        await q.fill('LS-45');
        const row = await page.evaluate(() => window.readerRows.find(r => r.id === 'LS-45'));
        for (const key of ['group', 'phase', 'evidence']) {
          await page.locator('[name=' + key + ']').selectOption(row[key]);
          assert.ok(new URLSearchParams(page.url().split('#')[1]).get(key) === row[key]);
        }
        await page.reload();
        assert.equal(await list.count(), 1);
        assert.equal(await list.locator('p').last().textContent(), row.blurb);
        await fits();
        await q.fill('ZZZimaginarymatch');
        assert.equal(await list.count(), 0);
        await page.getByText('Clear filters').click();
        assert.equal(await list.count(), 30);
        await q.fill('LS-45');
        await list.filter({hasText: 'LS-45 ·'}).first().locator('h2 a').click();
      } else {
        await page.getByRole('link', {name: 'subject', exact: true}).click();
        await page.locator('a[href$="logarithm-selections/index.html"]').first().click();
        await page.locator('a[href$="/ls-45/index.html"]').first().click();
      }
      assert.ok(page.url().endsWith('results/ls-45/index.html'));
      await fits();
      assert.equal(await page.locator('#statement, #scope').count(), 2);
      assert.deepEqual(errors, []);
      console.log('Passed offline at 320px, JavaScript enabled =', javaScriptEnabled);
    }
  } finally {
    await browser.close();
  }
})();
