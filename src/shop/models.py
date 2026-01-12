"""
Модуль с моделями данных для интернет-магазина
"""


class Product:
    """Класс для представления продукта"""

    def __init__(self, name: str, description: str, price: float, quantity: int):
        """
        Инициализация объекта Product

        Args:
            name: Название продукта
            description: Описание продукта
            price: Цена продукта
            quantity: Количество в наличии
        """
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity

    def __repr__(self):
        return (f"Product(name='{self.name}', "
                f"price={self.price}, quantity={self.quantity})")


class Category:
    """Класс для представления категории товаров"""

    # Атрибуты класса
    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: list):
        """
        Инициализация объекта Category

        Args:
            name: Название категории
            description: Описание категории
            products: Список товаров категории (объекты Product)
        """
        self.name = name
        self.description = description
        self.products = products

        # Увеличиваем счетчики
        Category.category_count += 1
        Category.product_count += len(products)

    def __repr__(self):
        return f"Category(name='{self.name}', products_count={len(self.products)})"

    def __len__(self):
        """Возвращает количество продуктов в категории"""
        return len(self.products)
