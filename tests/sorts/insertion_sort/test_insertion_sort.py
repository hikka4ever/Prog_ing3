from tasks.sorts.insertion_sort.solution import insertion_sort


def test_empty_array():
    """Проверка сортировки пустого массива."""
    assert insertion_sort([]) == []


def test_single_element():
    """Проверка массива с одним элементом (уже отсортирован)."""
    assert insertion_sort([5]) == [5]


def test_sorted_array():
    """Проверка уже отсортированного массива."""
    arr = [1, 2, 3, 4, 5]
    assert insertion_sort(arr) == [1, 2, 3, 4, 5]


def test_reverse_sorted_array():
    """Проверка массива, отсортированного в обратном порядке."""
    arr = [5, 4, 3, 2, 1]
    assert insertion_sort(arr) == [1, 2, 3, 4, 5]


def test_negative_numbers_and_duplicates():
    """Проверка массива с отрицательными числами и дубликатами."""
    arr = [3, -2, 1, -5, 0, -2]
    expected = [-5, -2, -2, 0, 1, 3]
    assert insertion_sort(arr) == expected
