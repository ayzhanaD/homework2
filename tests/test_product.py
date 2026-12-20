import pytest

from src.lawn_grass import LawnGrass
from src.product import Product
from src.smartphone import Smartphone


@pytest.fixture
def product():
    return Product("Товар", "Описание товара", 100.0, 5)


@pytest.fixture
def smartphone1():
    return Smartphone("Samsung Galaxy S23 Ultra", "256GB, Серый", 180000.0, 5, 95.5, "S23 Ultra", 256, "Серый")


@pytest.fixture
def smartphone2():
    return Smartphone("Iphone 15", "512GB, Gray space", 210000.0, 8, 98.2, "15", 512, "Gray space")


@pytest.fixture
def grass1():
    return LawnGrass("Газонная трава", "Элитная трава", 500.0, 20, "Россия", "7 дней", "Зеленый")


@pytest.fixture
def grass2():
    return LawnGrass("Газонная трава 2", "Выносливая трава", 450.0, 15, "США", "5 дней", "Темно-зеленый")


def test_product_init_and_methods(product, capsys):
    assert product.name == "Товар"
    assert product.price == 100.0
    assert str(product) == "Товар, 100.0 руб. Остаток: 5 шт."

    product.price = -50
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert product.price == 100.0

    product.price = 150.0
    assert product.price == 150.0

    new_prod = Product.new_product({"name": "Новый", "description": "Опис", "price": 200.0, "quantity": 3})
    assert new_prod.name == "Новый"


def test_smartphone_init(smartphone1):
    assert smartphone1.name == "Samsung Galaxy S23 Ultra"
    assert smartphone1.efficiency == 95.5
    assert smartphone1.model == "S23 Ultra"
    assert smartphone1.memory == 256
    assert smartphone1.color == "Серый"


def test_lawn_grass_init(grass1):
    assert grass1.name == "Газонная трава"
    assert grass1.country == "Россия"
    assert grass1.germination_period == "7 дней"
    assert grass1.color == "Зеленый"


def test_add_same_class(smartphone1, smartphone2, grass1, grass2):
    assert smartphone1 + smartphone2 == 180000.0 * 5 + 210000.0 * 8
    assert grass1 + grass2 == 500.0 * 20 + 450.0 * 15


def test_add_different_classes_raises_error(smartphone1, grass1, product):
    with pytest.raises(TypeError):
        _ = smartphone1 + grass1

    with pytest.raises(TypeError):
        _ = smartphone1 + product


def test_product_init(first_product: Product) -> None:
    assert first_product.name == "Samsung Galaxy S23 Ultra"
    assert first_product.description == "256GB, Серый цвет, 200MP камера"
    assert first_product.price == 180000.0
    assert first_product.quantity == 5


def test_new_product() -> None:
    product_data = {
        "name": "Xiaomi Redmi Note 11",
        "description": "1024GB, Синий",
        "price": 31000.0,
        "quantity": 14,
    }
    new_prod = Product.new_product(product_data)
    assert isinstance(new_prod, Product)
    assert new_prod.name == "Xiaomi Redmi Note 11"
    assert new_prod.description == "1024GB, Синий"
    assert new_prod.price == 31000.0
    assert new_prod.quantity == 14


def test_price_setter_positive(first_product: Product) -> None:
    first_product.price = 150000.0
    assert first_product.price == 150000.0


def test_price_setter_invalid(first_product: Product, capsys: pytest.CaptureFixture) -> None:
    first_product.price = -100
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert first_product.price == 180000.0

    first_product.price = 0
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert first_product.price == 180000.0


def test_product_str(first_product: Product) -> None:
    assert str(first_product) == "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт."


def test_product_add(first_product: Product, second_product: Product) -> None:
    assert first_product + second_product == 2580000.0
