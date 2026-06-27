from playwright.sync_api import Page


class CheckoutPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.contact_email = page.locator('input[type="email"], input#checkout_email, input[name*="email"]')
        self.first_name = page.locator('input[name*="first_name" i], input#checkout_shipping_address_first_name')
        self.last_name = page.locator('input[name*="last_name" i], input#checkout_shipping_address_last_name')
        self.address = page.locator('input[name*="address1" i], input#checkout_shipping_address_address1')
        self.city = page.locator('input[name*="city" i], input#checkout_shipping_address_city')
        self.postcode = page.locator('input[name*="zip" i], input#checkout_shipping_address_zip')
        self.phone = page.locator('input[name*="phone" i], input#checkout_shipping_address_phone')
        self.continue_button = page.locator('button:has-text("Continue")')
        self.place_order_button = page.locator('button:has-text("Pay now"), button:has-text("Complete order"), button:has-text("Place order")')

    def wait_for_page(self) -> None:
        self.page.wait_for_url("**/checkout**", timeout=60000)

    def fill_shipping_details(
        self,
        email: str,
        first_name: str,
        last_name: str,
        address: str,
        city: str,
        postcode: str,
        phone: str,
    ) -> None:
        if self.contact_email.count() > 0:
            self.contact_email.fill(email)
        if self.first_name.count() > 0:
            self.first_name.fill(first_name)
        if self.last_name.count() > 0:
            self.last_name.fill(last_name)
        if self.address.count() > 0:
            self.address.fill(address)
        if self.city.count() > 0:
            self.city.fill(city)
        if self.postcode.count() > 0:
            self.postcode.fill(postcode)
        if self.phone.count() > 0:
            self.phone.fill(phone)

    def continue_to_payment(self) -> None:
        if self.continue_button.count() > 0:
            self.continue_button.click()
            self.page.wait_for_load_state("networkidle")

    def place_order(self) -> None:
        if self.place_order_button.count() > 0:
            self.place_order_button.click()
            self.page.wait_for_load_state("networkidle")

    def is_on_checkout(self) -> bool:
        return "/checkout" in self.page.url
