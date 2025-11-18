from tasks.sorts.insertion_sort.solution import insertion_sort


def test():
    """Проверка пустого массива."""
    assert insertion_sort([]) == []

    """Проверка массива с одним элементом."""
    assert insertion_sort([5]) == [5]

    """Проверка уже отсортированного массива."""
    arr = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    assert insertion_sort(arr) == expected

    """Проверка массива, отсортированного в обратном порядке."""
    arr = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    assert insertion_sort(arr) == expected

    """Проверка массива с отрицательными числами и дубликатами."""
    arr = [3, -2, 1, -5, 0, -2]
    expected = [-5, -2, -2, 0, 1, 3]
    assert insertion_sort(arr) == expected
