"""
Реализация функции для проверки правильности скобочной последовательности.
"""


def is_correct_bracket_seq(s: str) -> bool:
    """
    Определяет, является ли заданная скобочная последовательность правильной.

    Args:
        s: Строка, содержащая только символы '()[]{}'.

    Returns:
        True, если последовательность правильная, иначе False.
    """
    stack = []

    mapping = {")": "(", "]": "[", "}": "{"}
    opening = {"(", "[", "{"}          # O(1) проверка открывающих скобок

    for char in s:                     # используем параметр s
        if char in opening:
            stack.append(char)
        elif char in mapping:          # char гарантированно закрывающая скобка
            if not stack or stack.pop() != mapping[char]:
                return False

    return not stack
