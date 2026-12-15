import { createContent } from './content';
import { login } from './login';
import { expect, test } from './test';

// Ported from the Cypress example: an editor opens the edit form of a page and
// saves it.
test.describe('Visit a page', () => {
  test.beforeEach(async ({ page }) => {
    await createContent(page, {
      contentType: 'Document',
      contentId: 'document',
      contentTitle: 'Test document',
    });
    await login(page);
  });

  test('As editor I can edit a Page', async ({ page }) => {
    await page.goto('/document');
    await page.goto('/document/edit');
    await page.locator('#toolbar-save').click();
    await expect(page).toHaveURL(/\/document$/);
  });
});
