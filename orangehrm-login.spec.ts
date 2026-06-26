import { test, expect } from '@playwright/test';

test.setTimeout(120000);

test('OrangeHRM login should load dashboard successfully', async ({ page }) => {
    await test.step('1. Wait until login page is fully loaded', async () => {
        await page.goto('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login', {
            waitUntil: 'domcontentloaded',
            timeout: 60000,
        });
        await page.waitForLoadState('networkidle', { timeout: 60000 });
        await expect(page).toHaveURL(/\/auth\/login/);
    });

    await test.step('2. Verify Username field visible', async () => {
        const usernameField = page.locator('input[name="username"]');
        await expect(usernameField).toBeVisible();
    });

    await test.step('3. Verify Password field visible', async () => {
        const passwordField = page.locator('input[name="password"]');
        await expect(passwordField).toBeVisible();
    });

    await test.step('4. Verify Login button visible', async () => {
        const loginButton = page.locator('button[type="submit"]');
        await expect(loginButton).toBeVisible();
    });

    await test.step('5. Enter Username', async () => {
        await page.fill('input[name="username"]', 'Admin');
        await expect(page.locator('input[name="username"]')).toHaveValue('Admin');
    });

    await test.step('6. Enter Password', async () => {
        await page.fill('input[name="password"]', 'admin123');
        await expect(page.locator('input[name="password"]')).toHaveValue('admin123');
    });

    await test.step('7. Click Login button', async () => {
        await page.click('button[type="submit"]');
    });

    await test.step('8. Wait until Dashboard page is completely loaded', async () => {
        await page.waitForURL(/dashboard/, { timeout: 30000 });
        await expect(page).toHaveURL(/\/dashboard/);
        await expect(page.locator('h6:has-text("Dashboard")')).toBeVisible();
        await expect(page.locator('aside.oxd-sidepanel').first()).toBeVisible();
    });

    await test.step('9. Capture dashboard screenshot', async () => {
        await page.screenshot({ path: 'dashboard.png', fullPage: true });
    });
});
