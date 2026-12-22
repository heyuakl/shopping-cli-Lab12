
import pytest

from shoppingcli.factories import discount, filter, tax, create_pipeline
from shoppingcli.decorators import retry
from shoppingcli.pipeline import CheckoutPipeline


def test_empty_products():
    """Проверяет фабрики на пустом списке товаров."""
    products = []

    assert discount(10)(products) == []
    assert filter("Одежда")(products) == []
    assert tax(0.2)(products) == []
    assert create_pipeline([discount(10)])(products) == []


def test_full_discount():
    """Проверяет скидку в 100 процентов."""
    products = [
        {
            "name": "Телефон",
            "category": "Электроника",
            "price": 1000
        }
    ]

    result = discount(100)(products)

    assert result[0]["price"] == 0


def test_zero_tax():
    """Проверяет налог со ставкой 0."""
    products = [
        {
            "name": "Телефон",
            "category": "Электроника",
            "price": 1000
        }
    ]

    result = tax(0)(products)

    assert result[0]["price"] == 1000


def test_retry_one_attempt():
    """Проверяет декоратор с одной попыткой."""

    attempts = []

    @retry(times=1)
    def example():
        attempts.append(1)
        return "Успех"

    assert example() == "Успех"
    assert len(attempts) == 1


def test_empty_checkout_pipeline():
    """Проверяет пустой список товаров в конвейере."""
    pipeline = CheckoutPipeline([
        discount(10),
        tax(0.2)
    ])

    assert pipeline.process([]) == []
