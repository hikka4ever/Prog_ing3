from tasks.recursion.binary_search.solution import binary_search


# Тест-кейсы для бинарного поиска
def test():
    """Проверка случая, когда элемент находится в середине массива."""
    arr = [10, 20, 30, 40, 50]
    target = 30
    assert binary_search(arr, target) == 2

    """Проверка случая, когда элемент находится на первом месте."""
    arr = [1, 5, 10, 15]
    target = 1
    assert binary_search(arr, target) == 0

    """Проверка случая, когда элемент находится на последнем месте."""
    arr = [1, 5, 10, 15]
    target = 15
    assert binary_search(arr, target) == 3

    """Проверка случая, когда элемента нет в массиве."""
    arr = [10, 20, 30, 40, 50]
    target = 25
    assert binary_search(arr, target) == -1

    """Проверка поиска в пустом массиве (граничный случай n=0)."""
    arr = []
    target = 100
    assert binary_search(arr, target) == -1
