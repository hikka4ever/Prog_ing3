import sys


def bubble_sort(arr: list[int]) -> list[list[int]]:
    """Возвращает снимки массива после каждого прохода с обменами.
    Если обменов не было ни разу, возвращает один снимок исходного массива.
    """
    n = len(arr)
    # Копия массива, чтобы не изменять исходный
    current_arr = list(arr)
    snapshots = []
    already_sorted = True

    # Внешний цикл отвечает за проходы
    for i in range(n - 1):
        swapped = False
        # Внутренний цикл выполняет сравнения и обмены
        # Самый большой элемент "всплывает" на позицию n-1-i
        for j in range(0, n - 1 - i):
            if current_arr[j] > current_arr[j + 1]:
                # Обмен
                current_arr[j], current_arr[j + 1] = (
                    current_arr[j + 1], current_arr[j])
                swapped = True
                already_sorted = False

        # Если были обмены, фиксируем состояние массива (снимок)
        if swapped:
            # Делаем глубокую копию для снимка
            snapshots.append(list(current_arr))
        # Если за весь проход обменов не было,
        # массив отсортирован, и можно прервать
        else:
            break

    # Требование: Если массив изначально отсортирован, вывести его один раз.
    if already_sorted:
        return [list(arr)]

    # Если массив был изменен, но обменов на последнем проходе не было
    # (значит, он уже отсортирован), то достаточно уже сделанных снимков.
    return snapshots


if __name__ == '__main__':
    # Чтение n
    try:
        n = int(input())
    except EOFError:
        sys.exit(0)  # Выход, если нет ввода

    # Чтение массива
    try:
        arr_str = input().split()
        arr = [int(x) for x in arr_str]
    except EOFError:
        arr = []  # Пустой массив, если нет второй строки

    # Вызов сортировки
    result_snapshots = bubble_sort(arr)

    # Вывод результатов в требуемом формате
    for snapshot in result_snapshots:
        print(*(snapshot))
