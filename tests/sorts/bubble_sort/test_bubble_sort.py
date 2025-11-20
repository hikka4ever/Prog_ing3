from tasks.sorts.bubble_sort.solution import bubble_sort


def test_example_with_swaps() -> None:
    """Проверка основного примера с несколькими обменами."""
    input_arr = [3, 7, 9, 4, 3, 1, 8, 5]
    expected_output = [
        [3, 7, 4, 3, 1, 8, 5, 9],  # после 1-го прохода
        [3, 4, 3, 1, 7, 5, 8, 9],  # после 2-го
        [3, 3, 1, 4, 5, 7, 8, 9],  # после 3-го
        [3, 1, 3, 4, 5, 7, 8, 9],  # после 4-го
        [1, 3, 3, 4, 5, 7, 8, 9]   # после 5-го (финальный)
    ]
    assert bubble_sort(input_arr.copy()) == expected_output


def test_already_sorted():
    """Проверка случая, когда массив уже отсортирован по возрастанию."""
    input_arr = [1, 2, 3, 4, 5]
    expected_output = [[1, 2, 3, 4, 5]]  # только один проход без обменов
    assert bubble_sort(input_arr.copy()) == expected_output


def test_minimal_array():
    """Проверка минимального массива из двух элементов
    с необходимостью обмена."""
    input_arr = [2, 1]
    expected_output = [[1, 2]]
    assert bubble_sort(input_arr.copy()) == expected_output


def test_reverse_sorted():
    """Проверка полностью перевёрнутого (обратно отсортированного) массива."""
    input_arr = [5, 4, 3, 2, 1]
    expected_output = [
        [4, 3, 2, 1, 5],
        [3, 2, 1, 4, 5],
        [2, 1, 3, 4, 5],
        [1, 2, 3, 4, 5]
    ]
    assert bubble_sort(input_arr.copy()) == expected_output


def test_with_duplicates_and_negatives():
    """Проверка массива с дубликатами и отрицательными числами."""
    input_arr = [7, -2, 7, -1, 0]
    expected_output = [
        [-2, 7, -1, 0, 7],   # после 1-го прохода
        [-2, -1, 0, 7, 7],   # после 2-го прохода (и завершение)
    ]
    assert bubble_sort(input_arr.copy()) == expected_output
