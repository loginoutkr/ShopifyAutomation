from playwright.sync_api import Page


class HomePage:
    BASE_URL = "https://sauce-demo.myshopify.com/"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.product_links = page.locator('a[id^="product-"]')
        self.cart_mobile_link = page.locator('a.cart.mobile.cart-target')
        self.cart_desktop_link = page.locator('a.toggle-drawer.cart.desktop')
        self.checkout_link = page.locator('a.checkout')
        self.header = page.locator('h1')

    def navigate(self) -> None:
        self.page.goto(self.BASE_URL, wait_until='networkidle')

    def wait_for_page(self) -> None:
        self.header.wait_for()

    def get_product_count(self) -> int:
        return self.product_links.count()

    def open_product_by_name(self, product_name: str) -> None:
        with self.page.expect_navigation(wait_until='networkidle'):
            self.page.click(f'a[id^="product-"]:has-text("{product_name}")')

    def open_first_product(self) -> None:
        with self.page.expect_navigation(wait_until='networkidle'):
            self.product_links.first.click()

    def open_cart(self) -> None:
        self.cart_mobile_link.click()

    def open_checkout(self) -> None:
        self.checkout_link.click()
