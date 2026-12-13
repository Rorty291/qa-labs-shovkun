import os
import re

from playwright.sync_api import Page, expect

USER = os.getenv("SAUCE_USER", "standard_user")
PASSWORD = "secret_sauce"


def login(page: Page, user: str = USER, password: str = PASSWORD) -> None:
    page.goto("/")
    page.get_by_test_id("username").fill(user)
    page.get_by_test_id("password").fill(password)
    page.get_by_test_id("login-button").click()


def test_reset_app_state_removes_cart_badge(page: Page):
    login(page)
    page.get_by_test_id("add-to-cart-sauce-labs-backpack").click()
    badge = page.locator(".shopping_cart_badge")
    expect(badge, "Передумова: після додавання товару лічильник має показувати 1").to_have_text("1")

    page.get_by_role("button", name="Open Menu").click()
    page.get_by_test_id("reset-sidebar-link").click()

    expect(badge, "Після Reset App State лічильник кошика має зникнути").to_have_count(0)


def test_continue_shopping_returns_to_catalog(page: Page):
    login(page)
    page.locator(".shopping_cart_link").click()
    expect(page, "Передумова: має бути відкрито кошик").to_have_url(re.compile(r"/cart\.html"))

    # Act
    page.get_by_test_id("continue-shopping").click()

    expect(page, "Continue Shopping має повертати на /inventory.html").to_have_url(
        re.compile(r"/inventory\.html")
    )
    expect(
        page.locator(".inventory_item"), "У каталозі мають відображатися 6 товарів"
    ).to_have_count(6)
