import pytest
from playwright.sync_api import Page
from ShopifyAutomation.pages.home_page import HomePage
from ShopifyAutomation.pages.product_page import ProductPage
from ShopifyAutomation.pages.cart_page import CartPage


@pytest.fixture(scope="function")
def home_page(page: Page) -> HomePage:
    home = HomePage(page)
    home.navigate()
    home.wait_for_page()
    return home


@pytest.fixture(scope="function")
def product_page(page: Page) -> ProductPage:
    return ProductPage(page)


@pytest.fixture(scope="function")
def cart_page(page: Page) -> CartPage:
    return CartPage(page)


def test_add_product_and_verify_cart(home_page: HomePage, product_page: ProductPage, cart_page: CartPage) -> None:
    home_page.open_product_by_name("Grey jacket")
    product_page.wait_for_page()

    product_name = product_page.get_product_name()
    product_price = product_page.get_product_price()
    assert "Grey jacket" in product_name
    assert "£" in product_price

    product_page.add_to_cart()

    cart_page.wait_for_page()
    item_count = cart_page.get_item_count()
    assert item_count >= 1
    assert "Total" in cart_page.get_cart_total()

    cart_page.update_note("Automated order note")
    if cart_page.note_field.count() > 0:
        assert cart_page.note_field.input_value() == "Automated order note"
