import { defineConfig } from '@playwright/test';
export default defineConfig({
  testDir: './tests/browser', workers: 1, timeout: 180_000,
  outputDir: 'artifacts/browser', reporter: 'list',
  use: { baseURL: process.env.TEST_BASE_URL || 'http://127.0.0.1:5189',
    channel: process.platform === 'win32' ? 'msedge' : undefined,
    viewport: { width: 1360, height: 900 }, headless: true,
    screenshot: 'only-on-failure', trace: 'retain-on-failure' },
  webServer: process.env.TEST_BASE_URL ? undefined : {
    command: '"' + (process.platform === 'win32' ? '.venv/Scripts/python.exe' : '.venv/bin/python') + '" -m uvicorn backend.main:app --host 127.0.0.1 --port 5189',
    env: { NOESIS_DEV: '0', NOESIS_DISABLE_MODEL: '1', NOESIS_DATA_DIR: '.local/browser-test' },
    url: 'http://127.0.0.1:5189/health', reuseExistingServer: false,
  },
});
