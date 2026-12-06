import { test, expect as baseExpect } from '@playwright/test';
import { mkdir } from 'node:fs/promises';
const expect = baseExpect.configure({ timeout: 30_000 });

async function enter(page, suffix = '?lang=en') {
  await page.goto('/rpg/noesis/' + suffix, { waitUntil: 'domcontentloaded' });
  const address = page.getByPlaceholder('e.g. 203.0.113.42');
  if (await address.isVisible()) {
    const ip = (await page.locator('body').innerText()).match(/This tunnel is hosted by:\s*(\d+\.\d+\.\d+\.\d+)/)?.[1];
    expect(ip).toBeTruthy();
    await address.fill(ip);
    await page.getByRole('button', { name: 'Continue', exact: true }).click();
  }
  await expect(page.locator('[data-faction-card]')).toHaveCount(3);
  if (suffix.includes('lang=en') && await page.locator('html').getAttribute('lang') !== 'en') {
    await page.locator('[data-language]:visible').click();
    await expect(page.locator('html')).toHaveAttribute('lang', 'en');
  }
}

test('first visit teaches play, English battle completes, language and progress resume', async ({ page }) => {
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await enter(page);
  await expect(page.locator('#difficulty-select')).toHaveValue('beginner');
  await expect(page.locator('#btn-src-builtin')).toContainText('English starter');
  await expect(page.locator('[data-course-upload]')).toHaveCount(1);
  await page.locator('#btn-launch-campaign').click();
  const guide = page.locator('#beginner-guide');
  await expect(guide).toBeVisible();
  await mkdir('artifacts/competition', { recursive: true });
  await page.screenshot({ path: 'artifacts/competition/desktop-guide.png' });
  await guide.locator('[data-guide="next"]').click();
  await guide.locator('[data-guide="next"]').click();
  await guide.getByRole('button', { name: 'Read the first note' }).click();
  await expect(guide).not.toBeVisible();
  await expect(page.locator('body')).toHaveAttribute('data-view', 'fullscreen');
  await expect(page.locator('#ws-root')).toContainText('Greetings');
  const cid = new URL(page.url()).searchParams.get('campaign');
  await page.locator('#codex-comprehend').click();
  await page.locator('#codex-battle').click();
  await page.locator('[data-act="standard"]').click();
  await page.locator('[data-b-opt="1"]').click();
  await expect(page.locator('.feedback-bar')).toContainText('Correct answer');
  await page.locator('#btn-battle-continue').click();
  await page.locator('[data-act="standard"]').click();
  await page.locator('[data-b-opt="2"]').click();
  await expect(page.locator('.feedback-bar')).toBeVisible();
  await expect(page.locator('#btn-battle-continue')).toContainText('Return to the map');
  await page.waitForTimeout(800); // Capture readable feedback after the short impact animation.
  await page.screenshot({ path: 'artifacts/competition/desktop-battle.png' });
  await page.locator('#btn-battle-continue').click();
  await page.locator('#top-bar [data-language]').click();
  await expect(page.locator('html')).toHaveAttribute('lang', 'zh-CN');
  await page.locator('#top-bar [data-language]').click();
  await expect(page.locator('html')).toHaveAttribute('lang', 'en');
  await page.reload({ waitUntil: 'domcontentloaded' });
  await expect(page.locator('#hud-difficulty')).toHaveText('Beginner');
  await expect(page.locator('#beginner-guide')).not.toBeVisible();
  expect(new URL(page.url()).searchParams.get('campaign')).toBe(cid);
  await page.locator('#top-bar [data-open-guide]').click();
  await expect(guide).toBeVisible();
  await page.keyboard.press('Escape');
  await expect(guide).not.toBeVisible();
  expect(errors).toEqual([]);
});

test('phone guide can be skipped and reopened; all submission pages are readable', async ({ page }) => {
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.setViewportSize({ width: 390, height: 844 });
  await enter(page, '?lang=zh');
  await page.locator('#btn-launch-campaign').click();
  const guide = page.locator('#beginner-guide');
  await expect(guide.locator('[data-guide="next"]')).toBeInViewport();
  await mkdir('artifacts/competition', { recursive: true });
  await page.screenshot({ path: 'artifacts/competition/mobile-guide.png' });
  await guide.locator('[data-guide="skip"]').click();
  await page.locator('[data-dock="codex"]').click();
  await page.locator('#codex-battle').click();
  await page.locator('[data-act="standard"]').click();
  await page.locator('[data-b-opt="0"]').click();
  await expect(page.locator('#btn-battle-continue')).toBeInViewport();
  await page.waitForTimeout(800);
  await page.screenshot({ path: 'artifacts/competition/mobile-battle.png' });
  for (const [path, text] of [['readme.html', '两位真实用户反馈'], ['ai-log.html', '迭代四'], ['feedback.html', '均已同意']]) {
    await page.goto('/competition/' + path, { waitUntil: 'domcontentloaded' });
    await expect(page.locator('main')).toContainText(text);
  }
  await page.screenshot({ path: 'artifacts/competition/mobile-docs.png', fullPage: true });
  expect(errors).toEqual([]);
});

for (const mobile of [false, true]) {
  test(`uploaded course can resume and enter real battle (${mobile ? 'phone' : 'desktop'})`, async ({ page }) => {
    if (mobile) await page.setViewportSize({ width: 390, height: 844 });
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    await enter(page);
    await page.locator('#course-upload summary').click();
    await expect(page.locator('#btn-import-course')).toBeVisible();
    await page.locator('#difficulty-select').selectOption('standard');
    await page.locator('#upload-course-title').fill('Motion revision');
    await page.locator('#upload-course-files').setInputFiles({ name: 'motion.txt', mimeType: 'text/plain', buffer: Buffer.from([
      'Speed: The distance travelled per unit time, measured in metres per second.',
      'Velocity: The rate of change of position with a specified direction.',
      'Acceleration: The rate of change of velocity over an elapsed time interval.',
      'Distance: The total length of the path travelled by an object.',
    ].join('\n')) });
    // Form input must not trigger battle hotkeys or open unrelated game views.
    await page.locator('#upload-course-title').press('1');
    await expect(page.locator('body')).toHaveAttribute('data-view', 'onboarding');
    await page.locator('#upload-course-title').fill('Motion revision');
    await page.locator('#btn-import-course').click();
    await expect(page.locator('#onboard-upload-status')).toContainText('Motion revision is ready', { timeout: 150_000 });
    await expect(page.locator('#difficulty-select')).toBeDisabled();
    await page.screenshot({ path: `artifacts/competition/${mobile ? 'mobile' : 'desktop'}-upload.png`, fullPage: true });
    await page.reload({ waitUntil: 'domcontentloaded' });
    await expect(page.locator('#onboard-upload-status')).toContainText('Motion revision is ready');
    await page.locator('#btn-launch-campaign').click();
    await page.locator('#beginner-guide [data-guide="skip"]').click();
    await expect(page.locator('#top-course-title')).toHaveText('Motion revision');
    await expect(page.locator('#hud-difficulty')).toHaveText('Standard');
    await page.locator('[data-dock="codex"]').click();
    await expect(page.locator('#ws-root')).toContainText('motion.txt');
    await page.locator('#codex-battle').click();
    await page.locator('[data-act="standard"]').click();
    await page.locator('[data-b-opt="0"]').click();
    await expect(page.locator('.feedback-bar')).toBeVisible();
    await expect(page.locator('#btn-battle-continue')).toBeVisible();
    await page.screenshot({ path: `artifacts/competition/${mobile ? 'mobile' : 'desktop'}-upload-battle.png` });
    expect(errors).toEqual([]);
  });
}
