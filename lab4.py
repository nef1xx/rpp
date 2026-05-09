import csv
import os


CSV_FILE = "data3.csv"


class Product:
    """Класс описывающий товар в магазине."""
    def __init__(self, article, name, quantity, price):
        self.article = article
        self.name = name
        self.quantity = quantity
        self.price = price

    def to_dict(self):
        """Преобразование объекта товара в словарь для сохранения в csv"""
        return {
            "артикул": self.article,
            "наименование": self.name,
            "количество": self.quantity,
            "цена": self.price
        }


class ProductStore:
    """Класс для работы с товарами магазина"""

    def __init__(self):
        self.products = {}

    def load_from_file(self, filename):
        """Загрузка товаров из CSV-файла."""
        if not os.path.exists(filename):
            return

        with open(filename, "r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file, delimiter=";")

            for row in reader:
                product = Product(
                    row["артикул"],
                    row["наименование"],
                    int(row["количество"]),
                    float(row["цена"])
                )

                self.products[product.article] = product

    def save_to_file(self, filename):
        """Сохранение товаров в CSV-файл"""
        with open(filename, "w", encoding="utf-8", newline="") as file:
            fieldnames = ["артикул", "наименование", "количество", "цена"]
            writer = csv.DictWriter(file, fieldnames=fieldnames, delimiter=";")

            writer.writeheader()

            for product in self.products.values():
                writer.writerow(product.to_dict())

    def add_product(self, product):
        """Добавление товара."""
        self.products[product.article] = product

    def print_products(self, products=None):
        """Вывод товаров на экран."""
        if products is None:
            products = self.products

        if not products:
            print("Список товаров пуст.")
            return

        print(f"{'Артикул':<10} {'Наименование':<20} {'Количество':<12} {'Цена':<10}")
        print("-" * 55)

        for product in products.values():
            print(
                f"{product.article:<10} "
                f"{product.name:<20} "
                f"{product.quantity:<12} "
                f"{product.price:<10.2f}"
            )

    def sort_by_name(self):
        sorted_items = sorted(
            self.products.items(),
            key=lambda item: item[1].name
        )

        return dict(sorted_items)

    def sort_by_price(self):
        sorted_items = sorted(
            self.products.items(),
            key=lambda item: item[1].price
        )

        return dict(sorted_items)

    def filter_by_quantity(self, min_quantity):
        result = {}

        for article, product in self.products.items():
            if product.quantity > min_quantity:
                result[article] = product

        return result


class DirectoryHelper:
    @staticmethod
    def count_files(directory):
        if not os.path.isdir(directory):
            raise FileNotFoundError("Указанная директория не существует.")

        count = 0

        for item in os.listdir(directory):
            path = os.path.join(directory, item)

            if os.path.isfile(path):
                count += 1

        return count


def input_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Ошибка: необходимо ввести целое число.")


def input_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Ошибка: необходимо ввести число.")


def create_product_from_input(store):
    article = input("Введите артикул: ")

    while article in store.products:
        print("Товар с таким артикулом уже существует.")
        article = input("Введите другой артикул: ")

    name = input("Введите наименование: ")

    quantity = input_int("Введите количество: ")
    while quantity < 0:
        print("Количество не может быть отрицательным.")
        quantity = input_int("Введите количество: ")

    price = input_float("Введите цену: ")
    while price < 0:
        print("Цена не может быть отрицательной.")
        price = input_float("Введите цену: ")

    return Product(article, name, quantity, price)


def menu():
    store = ProductStore()
    store.load_from_file(CSV_FILE)

    while True:
        print("\nФункции:")
        print("1 - посчитать количество файлов в директории")
        print("2 - вывести все товары")
        print("3 - сортировка по наименованию")
        print("4 - сортировка по цене")
        print("5 - вывести товары с количеством больше заданного")
        print("6 - добавить товар и сохранить в файл")
        print("0 - выход")

        choice = input("Ваш выбор: ")

        if choice == "1":
            directory = input("Введите путь к директории: ")

            try:
                count = DirectoryHelper.count_files(directory)
                print(f"Количество файлов в директории: {count}")
            except FileNotFoundError as error:
                print(f"Ошибка: {error}")

        elif choice == "2":
            store.print_products()

        elif choice == "3":
            sorted_products = store.sort_by_name()
            store.print_products(sorted_products)

        elif choice == "4":
            sorted_products = store.sort_by_price()
            store.print_products(sorted_products)

        elif choice == "5":
            min_quantity = input_int("Введите минимальное количество: ")
            filtered_products = store.filter_by_quantity(min_quantity)
            store.print_products(filtered_products)

        elif choice == "6":
            product = create_product_from_input(store)
            store.add_product(product)
            store.save_to_file(CSV_FILE)
            print(f"Данные сохранены в файл {CSV_FILE}")

        elif choice == "0":
            break

        else:
            print("Ошибка: выберите пункт меню от 0 до 6.")


if __name__ == "__main__":
    menu()