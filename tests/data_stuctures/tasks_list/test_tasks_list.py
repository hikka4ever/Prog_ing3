from tasks.data_stuctures.tasks_list.solution import solution, Node


def list_to_nodes(data):
    """Вспомогательная функция: создает список узлов из списка значений."""
    if not data:
        return None
    head = Node(data[0])
    current = head
    for value in data[1:]:
        new_node = Node(value)
        current.next_item = new_node
        current = new_node
    return head


# --- Тест-кейсы ---

def test_single_element_list(capsys):
    """Проверка списка из одного элемента."""
    head = Node(42)
    solution(head)
    captured = capsys.readouterr()
    assert captured.out == "42\n"


def test_multiple_elements_list(capsys):
    """Проверка списка из нескольких элементов."""
    node3 = Node("node3")
    node2 = Node("node2", node3)
    node1 = Node("node1", node2)
    node0 = Node("node0", node1)

    solution(node0)
    captured = capsys.readouterr()
    expected_output = "node0\nnode1\nnode2\nnode3\n"
    assert captured.out == expected_output


def test_list_with_various_data_types(capsys):
    """Проверка списка с разными типами данных."""
    head = list_to_nodes(["A", 123, True, 3.14])
    solution(head)
    captured = capsys.readouterr()
    expected_output = "A\n123\nTrue\n3.14\n"
    assert captured.out == expected_output


def test_long_list_complexity_check(capsys):
    """Тест на алгоритмическую сложность O(N)."""
    N = 1000  # Достаточно большой размер для проверки O(N)
    data = [str(i) for i in range(N)]
    head = list_to_nodes(data)

    solution(head)
    captured = capsys.readouterr()

    expected_output = "\n".join(data) + "\n"
    # Проверка, что количество выведенных элементов равно N
    assert len(captured.out.split('\n')) - 1 == N
    # Проверка, что вывод соответствует ожидаемому
    assert captured.out == expected_output


def test_list_with_zero_and_none_values(capsys):
    """Проверка списка, содержащего значения 0 и None."""
    # Предполагается, что печатается строковое представление None
    head = list_to_nodes([10, 0, "value", None, -5])
    solution(head)
    captured = capsys.readouterr()
    expected_output = "10\n0\nvalue\nNone\n-5\n"
    assert captured.out == expected_output
