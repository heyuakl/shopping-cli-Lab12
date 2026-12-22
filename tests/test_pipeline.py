
import pytest

from shoppingcli.pipeline import CheckoutPipeline
from shoppingcli.factories import discount, tax, filter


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
        }
    ]


def test_pipeline_len():
    """Проверяет количество операций в конвейере."""
    pipeline = CheckoutPipeline([
        discount(10),
        tax(0.2)
    ])

    assert len(pipeline) == 2


def test_pipeline_process(products):
    """Проверяет последовательную обработку товаров."""
    pipeline = CheckoutPipeline([
        discount(10),
        tax(0.2)
    ])

    result = pipeline.process(products)

    assert result[0]["price"] == 1080
    assert result[1]["price"] == 540


def test_pipeline_iteration():
    """Проверяет возможность перебора операций."""
    operations = [
        discount(10),
        tax(0.2)
    ]

    pipeline = CheckoutPipeline(operations)

    assert list(pipeline) == operations


def test_pipeline_order(products):
    """Проверяет порядок выполнения операций."""
    pipeline = CheckoutPipeline([
        filter("Одежда"),
        discount(10)
    ])

    result = pipeline.process(products)

    assert len(result) == 1
    assert result[0]["name"] == "Футболка"
    assert result[0]["price"] == 450


def test_empty_pipeline(products):
    """Проверяет конвейер без операций."""
    pipeline = CheckoutPipeline([])

    result = pipeline.process(products)

    assert result == products
    assert len(pipeline) == 0
