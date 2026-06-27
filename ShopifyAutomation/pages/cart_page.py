from playwright.sync_api import Page


class CartPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.title = page.locator('h1:has-text("My Cart")')
        self.item_rows = page.locator('form[action="/cart"] .row')
        self.note_field = page.locator('textarea#note')
        self.update_button = page.locator('button:has-text("Update")')
        self.checkout_button = page.locator('button:has-text("Check Out")')
        self.continue_shopping_link = page.locator('a:has-text("Continue Shopping")')
        self.total_price = page.locator('h2:has-text("Total")')

    def wait_for_page(self) -> None:
        self.title.wait_for()

    def get_item_count(self) -> int:
        return self.item_rows.count()

    def get_cart_total(self) -> str:
        return self.total_price.inner_text().strip()

    def update_note(self, note: str) -> None:
        self.note_field.fill(note)
        if self.update_button.count() > 0:
            try:
                self.update_button.click(force=True, timeout=5000)
                self.page.wait_for_load_state('networkidle')
            except Exception:
                # Some Shopify themes render the button but may not need a click action.
                pass

    def proceed_to_checkout(self) -> None:
        if self.checkout_button.count() > 0:
            self.checkout_button.click()
            self.page.wait_for_url('**/checkout', timeout=60000)

    def continue_shopping(self) -> None:
        self.continue_shopping_link.click()
        self.page.wait_for_url('**/collections/*', timeout=60000)
