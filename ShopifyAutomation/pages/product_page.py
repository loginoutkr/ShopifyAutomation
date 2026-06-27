from playwright.sync_api import Page


class ProductPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.title = page.locator('h1[itemprop="name"]')
        self.price = page.locator('h2#product-price .product-price')
        self.add_to_cart_button = page.locator('input#add')
        self.product_form = page.locator('form#product-form')
        self.variant_select = page.locator('select#product-select-option-0')

    def wait_for_page(self) -> None:
        self.title.wait_for()

    def get_product_name(self) -> str:
        return self.title.inner_text().strip()

    def get_product_price(self) -> str:
        return self.price.inner_text().strip()

    def add_to_cart(self) -> None:
        self.product_form.wait_for()
        self.product_form.evaluate('form => form.submit()')
        self.page.wait_for_url('**/cart', timeout=60000)
        self.page.wait_for_load_state('networkidle')

    def add_to_cart_by_form_submit(self) -> None:
        self.product_form.wait_for()
        self.product_form.evaluate('form => form.submit()')
        self.page.wait_for_url('**/cart', timeout=60000)
        self.page.wait_for_load_state('networkidle')

    def select_variant(self, option_text: str) -> None:
        self.variant_select.select_option(label=option_text)
