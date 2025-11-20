from tasks.recursion.binary_search.solution import binary_search


def test_element_in_middle():
    """Проверка случая, когда элемент находится в середине массива."""
    arr = [10, 20, 30, 40, 50]
    target = 30
    assert binary_search(arr, target) == 2


def test_element_first():
    """Проверка случая, когда элемент находится на первом месте."""
    arr = [1, 5, 10, 15]
    target = 1
    assert binary_search(arr, target) == 0


def test_element_last():
    """Проверка случая, когда элемент находится на последнем месте."""
    arr = [1, 5, 10, 15]
    target = 15
    assert binary_search(arr, target) == 3


def test_element_not_found():
    """Проверка случая, когда элемента нет в массиве."""
    arr = [10, 20, 30, 40, 50]
    target = 25
    assert binary_search(arr, target) == -1


def test_empty_array():
    """Проверка поиска в пустом массиве (граничный случай n=0)."""
    arr = []
    target = 100
    assert binary_search(arr, target) == -1
