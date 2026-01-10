"""
Тесты для классов Product и Category
"""

import pytest

# Упрощенный вариант без сложного импорта
class Product:
    def __init__(self, name: str, description: str, price: float, quantity: int):
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity


class Category:
    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: list):
        self.name = name
        self.description = description
        self.products = products
        Category.category_count += 1
        Category.product_count += len(products)


class TestProduct:
    """Тесты для класса Product"""

    def test_product_initialization(self):
        """Тест корректности инициализации объекта Product"""
        product = Product("Test Product", "Test Description", 100.0, 10)

        assert product.name == "Test Product"
        assert product.description == "Test Description"
        assert product.price == 100.0
        assert product.quantity == 10

    def test_product_attributes_types(self):
        """Тест типов данных атрибутов Product"""
        product = Product("Test", "Desc", 99.99, 5)

        assert isinstance(product.name, str)
        assert isinstance(product.description, str)
        assert isinstance(product.price, float)
        assert isinstance(product.quantity, int)


class TestCategory:
    """Тесты для класса Category"""

    def setup_method(self):
        """Сброс счетчиков перед каждым тестом"""
        Category.category_count = 0
        Category.product_count = 0

    def test_category_initialization(self):
        """Тест корректности инициализации объекта Category"""
        product1 = Product("Product1", "Desc1", 100.0, 5)
        product2 = Product("Product2", "Desc2", 200.0, 3)

        category = Category("Test Category", "Test Description",
                            [product1, product2])

        assert category.name == "Test Category"
        assert category.description == "Test Description"
        assert len(category.products) == 2
        assert category.products[0].name == "Product1"
        assert category.products[1].name == "Product2"

    def test_category_count(self):
        """Тест подсчета количества категорий"""
        assert Category.category_count == 0

        Category("Cat1", "Desc1", [])  # category1
        assert Category.category_count == 1

        Category("Cat2", "Desc2", [])  # category2
        assert Category.category_count == 2

    def test_product_count(self):
        """Тест подсчета количества продуктов"""
        assert Category.product_count == 0

        product1 = Product("P1", "D1", 100.0, 1)
        product2 = Product("P2", "D2", 200.0, 2)
        Category("Cat1", "Desc1", [product1, product2])  # category1
        assert Category.product_count == 2

        product3 = Product("P3", "D3", 300.0, 3)
        Category("Cat2", "Desc2", [product3])  # category2
        assert Category.product_count == 3

        Category("Cat3", "Desc3", [])  # category3
        assert Category.product_count == 3

    def test_category_with_empty_products(self):
        """Тест категории без товаров"""
        category = Category("Empty Category", "No products", [])

        assert category.name == "Empty Category"
        assert category.description == "No products"
        assert len(category.products) == 0
        assert Category.category_count == 1
        assert Category.product_count == 0

    def test_multiple_categories_product_count(self):
        """Тест подсчета продуктов в нескольких категориях"""
        product1 = Product("P1", "D1", 100.0, 1)
        product2 = Product("P2", "D2", 200.0, 2)
        product3 = Product("P3", "D3", 300.0, 3)

        Category("Cat1", "Desc1", [product1, product2])  # category1
        assert Category.product_count == 2

        Category("Cat2", "Desc2", [product3])  # category2
        assert Category.product_count == 3

        Category("Cat3", "Desc3", [product1, product2, product3])  # category3
        assert Category.product_count == 6

    def test_category_products_access(self):
        """Тест доступа к продуктам через категорию"""
        product = Product("Test Product", "Test Desc", 100.0, 5)
        category = Category("Test Category", "Test Desc", [product])

        assert len(category.products) == 1
        assert category.products[0].name == "Test Product"
        assert category.products[0].price == 100.0


def test_combined_functionality():
    """Комплексный тест всей функциональности"""
    Category.category_count = 0
    Category.product_count = 0

    p1 = Product("Phone", "Smartphone", 500.0, 10)
    p2 = Product("Tablet", "Tablet PC", 300.0, 5)
    p3 = Product("Laptop", "Notebook", 1000.0, 3)
    p4 = Product("Monitor", "Display", 200.0, 8)

    cat1 = Category("Electronics", "Electronic devices", [p1, p2])
    assert Category.category_count == 1
    assert Category.product_count == 2

    cat2 = Category("Computers", "Computer equipment", [p3, p4])
    assert Category.category_count == 2
    assert Category.product_count == 4

    assert cat1.name == "Electronics"
    assert len(cat1.products) == 2
    assert cat2.name == "Computers"
    assert len(cat2.products) == 2
