from tasks.data_stuctures.update_list.solution import solution, Node


# Вспомогательная функция для преобразования списка в односвязный список
def list_to_singly_linked_list(data_list):
    """Преобразует список значений в односвязный список и возвращает голову."""
    if not data_list:
        return None
    head = Node(data_list[0])
    current = head
    for value in data_list[1:]:
        current.next_item = Node(value)
        current = current.next_item
    return head


# Вспомогательная функция для преобразования односвязного списка
# в список в Python
def sll_to_list(head):
    """Преобразует односвязный список в список значений."""
    result = []
    current = head
    while current:
        result.append(current.value)
        current = current.next_item
    return result


def test_remove_head():
    """Удаление элемента с индексом 0 (головы списка)."""
    # Список: 1 -> 2 -> 3
    head = list_to_singly_linked_list([1, 2, 3])
    # Ожидаемый результат: 2 -> 3
    new_head = solution(head, 0)
    assert sll_to_list(new_head) == [2, 3]


def test_remove_middle():
    """Удаление элемента из середины списка (idx=1)."""
    # Список: 10 -> 20 -> 30 -> 40
    head = list_to_singly_linked_list([10, 20, 30, 40])
    # Ожидаемый результат: 10 -> 30 -> 40
    new_head = solution(head, 1)
    assert sll_to_list(new_head) == [10, 30, 40]


def test_remove_last():
    """Удаление последнего элемента списка."""
    # Список: "A" -> "B" -> "C"
    head = list_to_singly_linked_list(["A", "B", "C"])
    # Ожидаемый результат: "A" -> "B"
    new_head = solution(head, 2)
    assert sll_to_list(new_head) == ["A", "B"]


def test_remove_single_element():
    """Удаление единственного элемента в списке (idx=0)."""
    # Список: 5
    head = list_to_singly_linked_list([5])
    # Ожидаемый результат: None (пустой список)
    new_head = solution(head, 0)
    assert new_head is None


def test_complexity_check():
    """
    Проверка алгоритмической сложности O(N).
    Удаление элемента по индексу требует обхода списка, что является O(N).
    Этот тест проверяет удаление элемента с большим индексом.
    """
    # Создаем список из 5000 элементов
    data = list(range(5000))
    head = list_to_singly_linked_list(data)

    # Удаляем элемент с индексом 4998 (предпоследний)
    target_idx = 4998

    new_head = solution(head, target_idx)

    # Проверяем, что голова не изменилась
    assert new_head.value == 0

    # Проверяем, что удаленный элемент отсутствует
    result_list = sll_to_list(new_head)
    expected_list = data[:target_idx] + data[target_idx + 1:]

    assert len(result_list) == 4999
    assert result_list == expected_list
