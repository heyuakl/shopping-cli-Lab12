
import pytest

from shoppingcli.factories import discount, filter, tax, create_pipeline


@pytest.fixture
def products():
    """Тестовый список товаров."""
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


@pytest.mark.parametrize(
    "percent, expected",
    [
        (10, 900),
        (20, 800),
        (50, 500)
    ]
)
def test_discount(percent, expected, products):
    """Проверяет применение разных размеров скидки."""
    result = discount(percent)(products)

    assert result[0]["price"] == expected


def test_filter(products):
    """Проверяет фильтрацию товаров по категории."""
    result = filter("Одежда")(products)

    assert len(result) == 1
    assert result[0]["name"] == "Футболка"


def test_tax(products):
    """Проверяет добавление налога."""
    result = tax(0.2)(products)

    assert result[0]["price"] == 1200


def test_create_pipeline(products):
    """Проверяет последовательное выполнение операций."""
    operations = [
        discount(10),
        filter("Одежда")
    ]

    pipeline = create_pipeline(operations)
    result = pipeline(products)

    assert len(result) == 1
    assert result[0]["price"] == 450


def test_operations_do_not_change_original_products(products):
    """Проверяет, что операции не изменяют исходные товары."""
    discount(10)(products)

    assert products[0]["price"] == 1000
    assert products[1]["price"] == 500


def test_filter_returns_copies(products):
    """Проверяет, что фильтр возвращает копии словарей."""
    result = filter("Одежда")(products)

    assert result[0] == products[1]
    assert result[0] is not products[1]


def test_filter_without_matches(products):
    """Проверяет фильтрацию при отсутствии совпадений."""
    result = filter("Книги")(products)

    assert result == []
