import pytest

from src.category import Category
from src.lawn_grass import LawnGrass
from src.product import Product
from src.smartphone import Smartphone


@pytest.fixture
def category_smartphones():
    s1 = Smartphone("Samsung", "Desc", 100000.0, 2, 95.0, "S23", 256, "Black")
    return Category("Смартфоны", "Описание", [s1])


def test_category_str_and_products(category_smartphones):
    assert str(category_smartphones) == "Смартфоны, количество продуктов: 2 шт."
    assert "Samsung, 100000.0 руб. Остаток: 2 шт." in category_smartphones.products


def test_add_valid_products(category_smartphones):
    initial_count = Category.product_count
    s2 = Smartphone("Iphone", "Desc", 120000.0, 3, 98.0, "15", 512, "White")
    grass = LawnGrass("Трава", "Desc", 500.0, 10, "РФ", "7 дней", "Зеленый")

    category_smartphones.add_product(s2)
    category_smartphones.add_product(grass)

    assert Category.product_count == initial_count + 2


def test_add_invalid_product_raises_error(category_smartphones):
    with pytest.raises(TypeError):
        category_smartphones.add_product("Не продукт")

    with pytest.raises(TypeError):
        category_smartphones.add_product(123)


def test_category_init(first_category: Category) -> None:
    assert first_category.name == "Смартфоны"
    assert first_category.description == "Смартфоны как средство коммуникации"
    assert first_category.products == (
        "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт.\n"
        "Iphone 15, 210000.0 руб. Остаток: 8 шт.\n"
    )


def test_category_counters(first_category: Category, first_product: Product) -> None:
    assert Category.category_count == 1
    assert Category.product_count == 2
    assert first_category.category_count == 1
    assert first_category.product_count == 2

    second_category = Category(
        name="Телевизоры",
        description="Современные телевизоры",
        products=[first_product],
    )
    assert Category.category_count == 2
    assert Category.product_count == 3
    assert second_category.category_count == 2
    assert second_category.product_count == 3


def test_category_add_product(first_category: Category) -> None:
    new_product = Product(
        name='55" QLED 4K',
        description="Фоновая подсветка",
        price=123000.0,
        quantity=7,
    )
    first_category.add_product(new_product)

    assert Category.product_count == 3
    assert first_category.products == (
        "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт.\n"
        "Iphone 15, 210000.0 руб. Остаток: 8 шт.\n"
        '55" QLED 4K, 123000.0 руб. Остаток: 7 шт.\n'
    )


def test_category_str(first_category: Category) -> None:
    assert str(first_category) == "Смартфоны, количество продуктов: 13 шт."
