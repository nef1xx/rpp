import random

def input_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Ошибка: необходимо ввести целое число.")


def input_list_keyboard() -> list[int]:
    n = input_int("Введите количество элементов списка: ")
    while n <= 0:
        print("Количество элементов должно быть больше 0.")
        n = input_int("Введите количество элементов списка: ")
    numbers = []
    for i in range(n):
        value = input_int(f"Введите A[{i}]: ")
        numbers.append(value)
    return numbers

#автогенерация списка
def generate_list() -> list[int]:
    n = input_int("Введите количество элементов списка: ")

    while n <= 0:
        print("Количество элементов должно быть больше 0.")
        n = input_int("Введите количество элементов списка: ")

    left = input_int("Введите нижнюю границу генерации: ")
    right = input_int("Введите верхнюю границу генерации: ")

    while left > right:
        print("Нижняя граница не может быть больше верхней.")
        left = input_int("Введите нижнюю границу генерации: ")
        right = input_int("Введите верхнюю границу генерации: ")

    return [random.randint(left, right) for _ in range(n)]


def average_without_standard(numbers: list[int]) -> float:
    """Вычисление среднего арифметического без sum и len."""
    total = 0
    count = 0

    for number in numbers:
        total += number
        count += 1

    return total / count


def remove_elements_without_standard(numbers: list[int]) -> list[int]:
    """Удаление элементов без использования стандартных функций sum и len."""
    avg = average_without_standard(numbers)
    result = []

    for number in numbers:
        # Удаляем только четные элементы, которые больше среднего арифметического
        if not (number % 2 == 0 and number > avg):
            result.append(number)

    return result


def remove_elements_with_standard(numbers: list[int]) -> list[int]:
    """Удаление элементов с использованием стандартных функций sum и len."""
    avg = sum(numbers) / len(numbers)

    result = []
    for number in numbers:
        if not (number % 2 == 0 and number > avg):
            result.append(number)

    return result


def choose_input_method() -> list[int]:
    """Выбор способа ввода списка."""
    while True:
        print("\nВыберите способ ввода:")
        print("1 - ввод с клавиатуры")
        print("2 - автоматическая генерация")

        choice = input("Ваш выбор: ")

        if choice == "1":
            return input_list_keyboard()
        if choice == "2":
            return generate_list()

        print("Ошибка: выберите 1 или 2.")


def main():
    numbers = choose_input_method()

    print("\nИсходный список:")
    print(numbers)

    avg = average_without_standard(numbers)
    print(f"Среднее арифметическое: {avg:.2f}")

    result_without_standard = remove_elements_without_standard(numbers)
    result_with_standard = remove_elements_with_standard(numbers)

    print("\nРезультат без использования стандартных функций:")
    print(result_without_standard)

    print("\nРезультат с использованием стандартных функций:")
    print(result_with_standard)


if __name__ == "__main__":
    main()
