"""
Проверочный код для демонстрации работы классов
"""

from src.shop.models import Product, Category


def main():
    """Основная функция для демонстрации работы"""
    print("=" * 60)
    print("ДЕМОНСТРАЦИЯ РАБОТЫ КЛАССОВ PRODUCT И CATEGORY")
    print("=" * 60)

    # Сброс счетчиков
    Category.category_count = 0
    Category.product_count = 0

    print("\n1. Создание продуктов:")
    product1 = Product(
        "Samsung Galaxy S23 Ultra",
        "256GB, Серый цвет, 200MP камера",
        180000.0,
        5
    )
    product2 = Product(
        "Iphone 15",
        "512GB, Gray space",
        210000.0,
        8
    )
    product3 = Product(
        "Xiaomi Redmi Note 11",
        "1024GB, Синий",
        31000.0,
        14
    )

    print(f"   - {product1}")
    print(f"   - {product2}")
    print(f"   - {product3}")

    print("\n2. Создание категорий:")
    category1 = Category(
        "Смартфоны",
        "Смартфоны, как средство не только коммуникации, "
        "но и получения дополнительных функций для удобства жизни",
        [product1, product2, product3]
    )

    product4 = Product("55\" QLED 4K", "Фоновая подсветка", 123000.0, 7)
    category2 = Category(
        "Телевизоры",
        "Современный телевизор, который позволяет наслаждаться просмотром, "
        "станет вашим другом и помощником",
        [product4]
    )

    print(f"   - {category1}")
    print(f"   - {category2}")

    print("\n3. Статистика:")
    print(f"   Всего категорий: {Category.category_count}")
    print(f"   Всего продуктов: {Category.product_count}")
    print(f"   Продуктов в 'Смартфоны': {len(category1)}")
    print(f"   Продуктов в 'Телевизоры': {len(category2)}")

    print("\n4. Проверка атрибутов продуктов:")
    print(f"   {product1.name} - {product1.price} руб. - "
          f"{product1.quantity} шт.")
    print(f"   {product4.name} - {product4.price} руб. - "
          f"{product4.quantity} шт.")

    print("\n" + "=" * 60)
    print("ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА")
    print("=" * 60)


if __name__ == "__main__":
    main()
