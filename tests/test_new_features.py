import pytest

from src.category import Category
from src.lawn_grass import LawnGrass
from src.product import BaseProduct, LogMixin, Product
from src.smartphone import Smartphone


def test_base_product_is_abstract() -> None:
    with pytest.raises(TypeError):
        BaseProduct("Продукт1", "Описание продукта", 1200, 10)  # type: ignore[abstract]


def test_inheritance_chain() -> None:
    assert issubclass(Product, BaseProduct)
    assert issubclass(Product, LogMixin)
    assert Smartphone.__bases__ == (Product,)
    assert LawnGrass.__bases__ == (Product,)


def test_product_log_mixin(capsys: pytest.CaptureFixture[str]) -> None:
    product = Product("Продукт1", "Описание продукта", 1200, 10)
    captured = capsys.readouterr()

    expected = "Product('Продукт1', 'Описание продукта', 1200, 10)"
    assert captured.out.strip() == expected
    assert repr(product) == expected


def test_smartphone_log_mixin(capsys: pytest.CaptureFixture[str]) -> None:
    phone = Smartphone(
        "Samsung Galaxy S23 Ultra",
        "256GB, Серый цвет, 200MP камера",
        180000.0,
        5,
        95.5,
        "S23 Ultra",
        256,
        "Серый",
    )
    captured = capsys.readouterr()

    expected = (
        "Smartphone('Samsung Galaxy S23 Ultra', "
        "'256GB, Серый цвет, 200MP камера', 180000.0, 5)"
    )
    assert captured.out.strip() == expected
    assert repr(phone) == expected


def test_lawn_grass_log_mixin(capsys: pytest.CaptureFixture[str]) -> None:
    grass = LawnGrass(
        "Газонная трава",
        "Элитная трава для газона",
        500.0,
        20,
        "Россия",
        "7 дней",
        "Зеленый",
    )
    captured = capsys.readouterr()

    expected = (
        "LawnGrass('Газонная трава', 'Элитная трава для газона', 500.0, 20)"
    )
    assert captured.out.strip() == expected
    assert repr(grass) == expected


def test_category_works_with_subclasses() -> None:
    phone = Smartphone(
        "Iphone 15",
        "512GB, Gray space",
        210000.0,
        8,
        98.2,
        "15",
        512,
        "Gray space",
    )
    grass = LawnGrass(
        "Газонная трава 2",
        "Выносливая трава",
        450.0,
        15,
        "США",
        "5 дней",
        "Темно-зеленый",
    )
    category = Category("Смешанная", "Разные товары", [phone])
    category.add_product(grass)

    assert "Iphone 15, 210000.0 руб. Остаток: 8 шт." in category.products
    assert "Газонная трава 2, 450.0 руб. Остаток: 15 шт." in category.products


def test_product_zero_quantity_raises() -> None:
    with pytest.raises(
        ValueError,
        match="Товар с нулевым количеством не может быть добавлен",
    ):
        Product("Бракованный товар", "Неверное количество", 1000.0, 0)


def test_product_negative_quantity_raises() -> None:
    with pytest.raises(ValueError):
        Product("Бракованный товар", "Отрицательное количество", 1000.0, -3)


def test_category_middle_price() -> None:
    product1 = Product("Товар 1", "Описание 1", 100.0, 2)
    product2 = Product("Товар 2", "Описание 2", 200.0, 5)
    category = Category("Тест", "Описание", [product1, product2])

    assert category.middle_price() == 150.0


def test_category_middle_price_empty() -> None:
    empty_category = Category("Пустая", "Без товаров", [])

    assert empty_category.middle_price() == 0
