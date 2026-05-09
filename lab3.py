import csv
import os


CSV_FILE = "data3.csv"


def count_files_in_directory(directory: str):
    if not os.path.isdir(directory):
        raise FileNotFoundError("Указанная директория не существует.")

    count = 0

    for item in os.listdir(directory):
        path = os.path.join(directory, item)

        if os.path.isfile(path):
            count += 1

    return count


def load_products(filename: str):
    products = {}

    if not os.path.exists(filename):
        return products

    with open(filename, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file, delimiter=";")

        for row in reader:
            article = row["артикул"]
            products[article] = {
                "наименование": row["наименование"],
                "количество": int(row["количество"]),
                "цена": float(row["цена"])
            }

    return products


def save_products(filename: str, products: dict[str, dict]):
    with open(filename, "w", encoding="utf-8", newline="") as file:
        fieldnames = ["артикул", "наименование", "количество", "цена"]
        writer = csv.DictWriter(file, fieldnames=fieldnames, delimiter=";")

        writer.writeheader()

        for article, product in products.items():
            writer.writerow({
                "артикул": article,
                "наименование": product["наименование"],
                "количество": product["количество"],
                "цена": product["цена"]
            })


def print_products(products: dict[str, dict]):
    if not products:
        print("Список товаров пуст.")
        return

    print(f"{'Артикул':<10} {'Наименование':<20} {'Количество':<12} {'Цена':<10}")
    print("-" * 55)

    for article, product in products.items():
        print(
            f"{article:<10} "
            f"{product['наименование']:<20} "
            f"{product['количество']:<12} "
            f"{product['цена']:<10.2f}"
        )


def sort_by_name(products: dict[str, dict]):
    sorted_items = sorted(products.items(), key=lambda item: item[1]["наименование"])
    return dict(sorted_items)


def sort_by_price(products: dict[str, dict]):
    sorted_items = sorted(products.items(), key=lambda item: item[1]["цена"])
    return dict(sorted_items)


def filter_by_quantity(products: dict[str, dict], min_quantity: int):
    result = {}

    for article, product in products.items():
        if product["количество"] > min_quantity:
            result[article] = product

    return result


def input_int(prompt: str):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Ошибка: необходимо ввести целое число.")


def input_float(prompt: str):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Ошибка: необходимо ввести число.")


def add_product(products: dict[str, dict]):
    article = input("Введите артикул: ")

    while article in products:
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

    products[article] = {
        "наименование": name,
        "количество": quantity,
        "цена": price
    }

    print("Товар добавлен.")


def menu():
    products = load_products(CSV_FILE)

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
                count = count_files_in_directory(directory)
                print(f"Количество файлов в директории: {count}")
            except FileNotFoundError as error:
                print(f"Ошибка: {error}")

        elif choice == "2":
            print_products(products)

        elif choice == "3":
            print_products(sort_by_name(products))

        elif choice == "4":
            print_products(sort_by_price(products))

        elif choice == "5":
            min_quantity = input_int("Введите минимальное количество: ")
            print_products(filter_by_quantity(products, min_quantity))

        elif choice == "6":
            add_product(products)
            save_products(CSV_FILE, products)
            print(f"Данные сохранены в файл {CSV_FILE}")

        elif choice == "0":
            break

        else:
            print("Ошибка: выберите пункт меню от 0 до 6.")


if __name__ == "__main__":
    menu()
