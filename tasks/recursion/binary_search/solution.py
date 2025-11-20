"""
Реализация классического бинарного поиска по отсортированному массиву.
"""


def binary_search(arr: list[int], target: int) -> int:
    """
    Выполняет бинарный поиск целевого значения в отсортированном массиве.

    Возвращает индекс найденного элемента или -1, если элемент отсутствует.
    """
    def _recursive_search(left: int, right: int) -> int:
        if left > right:
            return -1

        # Вычисляем средний индекс,
        # избегая переполнения для очень больших массивов
        mid = left + (right - left) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            # Целевое значение в правой половине
            return _recursive_search(mid + 1, right)
        else:
            # Целевое значение в левой половине
            return _recursive_search(left, mid - 1)

    return _recursive_search(0, len(arr) - 1)
