from tasks.sorts.bubble_sort.solution import bubble_sort


# Тесты из примера
def test():
    """Проверка первого примера с обменами."""
    input_arr = [3, 7, 9, 4, 3, 1, 8, 5]
    expected_output = [
        [3, 7, 4, 3, 1, 8, 5, 9],  # 1-й проход
        [3, 4, 3, 1, 7, 5, 8, 9],  # 2-й проход
        [3, 3, 1, 4, 5, 7, 8, 9],  # 3-й проход
        [3, 1, 3, 4, 5, 7, 8, 9],  # 4-й проход
        [1, 3, 3, 4, 5, 7, 8, 9]   # 5-й проход
    ]
    assert bubble_sort(input_arr) == expected_output

    """Проверка второго примера: массив уже отсортирован."""
    input_arr = [1, 2, 3, 4, 5]
    expected_output = [[1, 2, 3, 4, 5]]
    assert bubble_sort(input_arr) == expected_output

    """Проверка минимального размера массива (n=2) с обменом."""
    input_arr = [2, 1]
    expected_output = [[1, 2]]
    assert bubble_sort(input_arr) == expected_output

    """Проверка полностью отсортированного в обратном порядке массива."""
    input_arr = [5, 4, 3, 2, 1]
    expected_output = [
        [4, 3, 2, 1, 5],  # 1-й проход
        [3, 2, 1, 4, 5],  # 2-й проход
        [2, 1, 3, 4, 5],  # 3-й проход
        [1, 2, 3, 4, 5]   # 4-й проход
    ]
    assert bubble_sort(input_arr) == expected_output

    """Проверка массива с дубликатами и отрицательными числами."""
    input_arr = [7, -2, 7, -1, 0]
    expected_output = [
        [-2, 7, -1, 0, 7],  # 1-й проход
        [-2, -1, 0, 7, 7],  # 2-й проход
    ]
    assert bubble_sort(input_arr) == expected_output
