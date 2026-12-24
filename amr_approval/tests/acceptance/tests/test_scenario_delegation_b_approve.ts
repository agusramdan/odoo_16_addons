import { expect, test } from '@playwright/test';

// Acceptance spec: ../specs/test_scenario_delegation_b_approve.md

function requiredEnv(name: string): string {
  const value = process.env[name];
  if (!value) {
    throw new Error(`Missing required environment variable: ${name}`);
  }
  return value;
}

test('delegate B opens and approves the delegated assignment', async ({ page }) => {
  const baseUrl = requiredEnv('ODOO_URL');
  const database = requiredEnv('ODOO_DATABASE');
  const credentials = JSON.parse(requiredEnv('ODOO_ACTOR_CREDENTIALS_JSON')) as Record<string, string>;
  const login = 'acceptance_delegate_b';
  const password = credentials[login];
  if (!password) throw new Error('Missing generated password for the declared UI actor');
  const marker = requiredEnv('ACCEPTANCE_MARKER');
  const waitingActionId = requiredEnv('ODOO_WAITING_ACTION_ID');

  await page.goto(`/web/login?db=${encodeURIComponent(database)}`);
  await page.locator('input[name="login"]').fill(login);
  await page.locator('input[name="password"]').fill(password);
  await page.locator('button[type="submit"]').click();
  await expect(page.locator('.o_main_navbar')).toBeVisible();

  const waitingListUrl = new URL('/web', baseUrl);
  waitingListUrl.searchParams.set('db', database);
  waitingListUrl.hash = `action=${waitingActionId}`;
  await page.goto(waitingListUrl.toString());

  const assignment = page.getByRole('row').filter({ hasText: marker });
  await expect(assignment).toHaveCount(1);
  await assignment.getByRole('button', { name: 'Show Detail' }).click();

  const approvalForm = page.locator('.o_form_view');
  await expect(approvalForm).toBeVisible();
  const approveButton = approvalForm.getByRole('button', { name: 'Approve', exact: true });
  await expect(approveButton).toBeVisible();
  await approveButton.click();
  await expect(approvalForm.getByText(/^approved$/i)).toBeVisible();

  await approvalForm.getByRole('tab', { name: 'Audit Log' }).click();
  const approvalAudit = approvalForm.getByRole('row').filter({ hasText: 'Acceptance Delegate B' });
  await expect(approvalAudit).toHaveCount(1);
  await expect(approvalAudit).toContainText(/approve/i);

  await page.goto(waitingListUrl.toString());
  await expect(page.getByRole('row').filter({ hasText: marker })).toHaveCount(0);
});
