from playwright.sync_api import Page


class OrderConfirmationPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.thank_you_heading = page.locator('h1:has-text("Thank you"), h2:has-text("Thank you")')
        self.order_number = page.locator('p:has-text("Order #"), div:has-text("Order #"), span:has-text("#")')

    def wait_for_page(self) -> None:
        self.thank_you_heading.wait_for(timeout=60000)

    def get_order_number(self) -> str:
        return self.order_number.first.inner_text().strip()
