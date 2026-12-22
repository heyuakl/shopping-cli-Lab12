
import pytest

from shoppingcli.analyzers import ShoppingCart
from shoppingcli.factories import discount, tax


@pytest.fixture
def products():
    return [
        {
            "name": "Телефон",
            "category": "Электроника",
            "price": 1000
        },
        {
            "name": "Футболка",
            "category": "Одежда",
            "price": 500
        },
        {
            "name": "Наушники",
            "category": "Электроника",
            "price": 2000
        },
        {
            "name": "Кроссовки",
            "category": "Одежда",
            "price": 3000
        }
    ]


def test_cart_len(products):
    """Проверяет количество товаров в корзине."""
    cart = ShoppingCart(products)

    assert len(cart) == 4


def test_cart_history(products):
    """Проверяет сохранение истории операций."""
    cart = ShoppingCart(products)

    cart(discount(10))
    cart(tax(0.2))

    assert cart.history() == ["apply_disc", "apply_tax"]


def test_cart_string(products):
    """Проверяет строковое представление корзины."""
    cart = ShoppingCart(products)

    result = str(cart)

    assert "Содержимое корзины:" in result
    assert "Телефон" in result
    assert "Футболка" in result
    assert "Наушники" in result
    assert "Кроссовки" not in result
    assert "..." in result


def test_cart_history_independence(products):
    """Проверяет, что изменение истории-копии не меняет оригинал."""
    cart = ShoppingCart(products)

    cart(discount(10))
    history = cart.history()
    history.append("test_operation")

    assert cart.history() == ["apply_disc"]


def test_empty_cart():
    """Проверяет работу пустой корзины."""
    cart = ShoppingCart([])

    assert len(cart) == 0
    assert str(cart) == "Содержимое корзины:\n"
    assert cart.history() == []
