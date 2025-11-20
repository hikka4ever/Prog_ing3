class Node:
    """
    Класс для представления узла односвязного списка.
    """
    def __init__(self, value, next_item=None):
        self.value = value
        self.next_item = next_item


def solution(node: Node):
    """
    Печатает все элементы односвязного списка,
    начиная с заданного узла (головы).

    Каждый элемент печатается на новой строке.

    node: Голова односвязного списка.
    """
    current = node
    while current is not None:
        print(current.value)
        current = current.next_item
