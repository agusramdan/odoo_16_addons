import { test, expect } from '@playwright/test';

test('seed', async ({ page }) => {
  const actorLogin = process.env.ODOO_ACTOR_LOGIN;
  const actorPassword = process.env.ODOO_ACTOR_PASSWORD;
  const required = [
    process.env.ODOO_URL,
    process.env.ODOO_DATABASE,
    actorLogin,
    actorPassword,
  ];
  if (required.some((value) => !value)) {
    test.skip(true, 'Start an approved acceptance manual session before using Test Agents.');
  }

  const loginUrl = new URL('/web/login', required[0]!);
  loginUrl.searchParams.set('db', required[1]!);
  await page.goto(loginUrl.toString());
  await page.locator('input[name="login"]').fill(required[2]!);
  await page.locator('input[name="password"]').fill(required[3]!);
  await page.locator('button[type="submit"]').click();
  await expect(page.locator('.o_main_navbar')).toBeVisible();
});
