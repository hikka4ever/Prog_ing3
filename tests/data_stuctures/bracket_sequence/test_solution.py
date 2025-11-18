from tasks.data_stuctures.bracket_sequence.solution import is_correct_bracket_seq


def test():
    """Тесты для правильных скобочных последовательностей."""
    # Пример 1 из условия
    assert is_correct_bracket_seq("{[()]}") is True
    # Пример 2 из условия
    assert is_correct_bracket_seq("()") is True
    # Пустая строка (условие)
    assert is_correct_bracket_seq("") is True

    """Тесты для неправильных последовательностей"""
    # Неверный тип закрывающей скобки
    assert is_correct_bracket_seq("([)]") is False
    # Неверный тип закрывающей скобки
    assert is_correct_bracket_seq("{[}") is False
    # Скобки в неправильном порядке
    assert is_correct_bracket_seq(")(]") is False
