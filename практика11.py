class MatrixEntity:
    def __init__(self, matrix_data):
        self.matrix_values = matrix_data
        self.rows_count = len(matrix_data)
        self.cols_count = len(matrix_data[0]) if self.rows_count > 0 else 0

    def display_content(self):
        """Печать матрицы с форматированием :g для чистоты вывода"""
        for row in self.matrix_values:
            print(' '.join(f"{round(element, 2):g}" for element in row))

    def sum_with(self, other_matrix):
        """Поэлементное сложение матриц"""
        if self.rows_count != other_matrix.rows_count or self.cols_count != other_matrix.cols_count:
            print("Размерности объектов не совпадают.")
            return None

        result_matrix = [
            [self.matrix_values[row][col] + other_matrix.matrix_values[row][col]
             for col in range(self.cols_count)]
            for row in range(self.rows_count)
        ]
        return MatrixEntity(result_matrix)

    def scalar_product(self, multiplier):
        """Умножение на произвольное число"""
        scaled_matrix = [
            [value * multiplier for value in row]
            for row in self.matrix_values
        ]
        return MatrixEntity(scaled_matrix)

    def cross_product(self, second_matrix):
        """Матричное умножение (строка на столбец)"""
        if self.cols_count != second_matrix.rows_count:
            print("Умножение невозможно: несовпадение сторон.")
            return None

        product_matrix = [
            [
                sum(
                    self.matrix_values[row][k] * second_matrix.matrix_values[k][col]
                    for k in range(self.cols_count)
                )
                for col in range(second_matrix.cols_count)
            ]
            for row in range(self.rows_count)
        ]
        return MatrixEntity(product_matrix)

    def flip(self, transform_type=1):
        """Отражение и транспонирование матрицы"""
        if transform_type == 1:
            transformed_matrix = [
                [self.matrix_values[col][row] for col in range(self.rows_count)]
                for row in range(self.cols_count)
            ]
        elif transform_type == 2:
            transformed_matrix = [
                [
                    self.matrix_values[self.rows_count - 1 - col][self.cols_count - 1 - row]
                    for col in range(self.rows_count)
                ]
                for row in range(self.cols_count)
            ]
        elif transform_type == 3:
            transformed_matrix = [row[::-1] for row in self.matrix_values]
        elif transform_type == 4:
            transformed_matrix = self.matrix_values[::-1]
        else:
            return None

        return MatrixEntity(transformed_matrix)

    def get_determinant(self):
        """Публичный интерфейс для получения определителя"""
        if self.rows_count != self.cols_count:
            print("Требуется только квадратная структура.")
            return None

        return self._compute_det(self.matrix_values)

    def _compute_det(self, matrix_part):
        """Внутренний рекурсивный поиск детерминанта"""
        matrix_size = len(matrix_part)

        if matrix_size == 1:
            return matrix_part[0][0]

        if matrix_size == 2:
            return (
                matrix_part[0][0] * matrix_part[1][1]
                - matrix_part[0][1] * matrix_part[1][0]
            )

        determinant_value = 0

        for column_index in range(matrix_size):
            minor_matrix = [
                row[:column_index] + row[column_index + 1:]
                for row in matrix_part[1:]
            ]

            determinant_value += (
                (-1) ** column_index
                * matrix_part[0][column_index]
                * self._compute_det(minor_matrix)
            )

        return determinant_value

    def get_inverse(self):
        """Генерация обратной матрицы"""
        determinant_value = self.get_determinant()

        if not determinant_value:
            print("Матрица необратима (определитель = 0).")
            return None

        matrix_dimension = self.rows_count
        cofactor_matrix = []

        for row_index in range(matrix_dimension):
            cofactor_row = []

            for column_index in range(matrix_dimension):
                minor_matrix = [
                    row[:column_index] + row[column_index + 1:]
                    for current_row, row in enumerate(self.matrix_values)
                    if current_row != row_index
                ]

                cofactor_row.append(
                    ((-1) ** (row_index + column_index))
                    * self._compute_det(minor_matrix)
                )

            cofactor_matrix.append(cofactor_row)

        inverse_matrix = [
            [
                cofactor_matrix[col][row] / determinant_value
                for col in range(matrix_dimension)
            ]
            for row in range(matrix_dimension)
        ]

        return MatrixEntity(inverse_matrix)


def input_matrix_flow():
    """Сценарий ручного ввода матрицы"""
    while True:
        try:
            size_data = input("Укажите габариты (Строки Столбцы): ").split()
            rows, cols = int(size_data[0]), int(size_data[1])
            break
        except (ValueError, IndexError):
            print("Ошибка: введите два целых значения через пробел.")

    matrix_rows = []

    print(f"Введите значения для сетки {rows}x{cols}:")

    for row_index in range(rows):
        while True:
            input_values = input(f"Строка {row_index + 1} > ").split()

            if len(input_values) != cols:
                print(f"Должно быть ровно {cols} элементов.")
                continue

            try:
                matrix_rows.append([float(number) for number in input_values])
                break
            except ValueError:
                print("Допускаются только числа.")

    return MatrixEntity(matrix_rows)


def run_app():
    """Точка входа и управление меню"""
    while True:
        print("\n=== КОНСОЛЬНЫЙ ВЫЧИСЛИТЕЛЬ ===")
        print("1. Сложение\n2. Скалярное умножение\n3. Матричное произведение")
        print("4. Трансформация\n5. Определитель\n6. Инвертирование\n0. Выйти")

        operation_choice = input("Выбор операции: ")

        if operation_choice == '1':
            first_matrix = input_matrix_flow()
            second_matrix = input_matrix_flow()

            result_matrix = first_matrix.sum_with(second_matrix)

            if result_matrix:
                result_matrix.display_content()

        elif operation_choice == '2':
            matrix_object = input_matrix_flow()

            try:
                scalar_value = float(input("Число: "))
                matrix_object.scalar_product(scalar_value).display_content()
            except ValueError:
                print("Некорректный ввод числа.")

        elif operation_choice == '3':
            first_matrix = input_matrix_flow()
            second_matrix = input_matrix_flow()

            result_matrix = first_matrix.cross_product(second_matrix)

            if result_matrix:
                result_matrix.display_content()

        elif operation_choice == '4':
            print("Оси: 1-Гл, 2-Поб, 3-Верт, 4-Гор")

            transform_id = input("ID типа: ")

            if transform_id in '1234':
                input_matrix_flow().flip(int(transform_id)).display_content()

        elif operation_choice == '5':
            determinant_result = input_matrix_flow().get_determinant()

            if determinant_result is not None:
                print(f"Детерминант: {determinant_result}")

        elif operation_choice == '6':
            inverse_result = input_matrix_flow().get_inverse()

            if inverse_result:
                inverse_result.display_content()

        elif operation_choice == '0':
            print("Выход из системы...")
            break


if __name__ == "__main__":
    run_app()