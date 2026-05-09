
import numpy


def input_int(prompt: str):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Ошибка: необходимо ввести целое число.")


def generate_matrix(rows: int, cols: int, left: int, right: int):
    return numpy.random.randint(left, right + 1, size=(rows, cols))


def process_matrix(matrix: numpy.ndarray):
    result = matrix.astype(float).copy()

    for i in range(result.shape[0]):
        max_value = numpy.max(result[i])

        if max_value != 0:
            result[i] = result[i] / max_value

    return result


def save_result(filename: str, source_matrix: numpy.ndarray, result_matrix: numpy.ndarray):
    with open(filename, "w", encoding="utf-8") as file:
        file.write("Исходная матрица:\n")
        file.write(str(source_matrix))
        file.write("\n\nРезультат обработки:\n")
        file.write(str(result_matrix))


def main():
    rows = input_int("Введите количество строк N: ")
    while rows <= 0:
        print("Количество строк должно быть больше 0.")
        rows = input_int("Введите количество строк N: ")

    cols = input_int("Введите количество столбцов M: ")
    while cols <= 0:
        print("Количество столбцов должно быть больше 0.")
        cols = input_int("Введите количество столбцов M: ")

    left = input_int("Введите нижнюю границу генерации: ")
    right = input_int("Введите верхнюю границу генерации: ")

    while left > right:
        print("Нижняя граница не может быть больше верхней.")
        left = input_int("Введите нижнюю границу генерации: ")
        right = input_int("Введите верхнюю границу генерации: ")

    matrix = generate_matrix(rows, cols, left, right)
    result = process_matrix(matrix)

    print("\nИсходная матрица:")
    print(matrix)

    print("\nРезультат обработки:")
    print(result)

    save_result("task2_result.txt", matrix, result)
    print("\nДанные сохранены в файл task2_result.txt")


if __name__ == "__main__":
    main()
