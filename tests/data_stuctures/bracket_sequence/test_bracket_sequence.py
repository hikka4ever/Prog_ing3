from tasks.data_stuctures.bracket_sequence.solution import is_correct_bracket_seq


def test_valid_sequences():
    """Тесты для правильных скобочных последовательностей."""
    # Пример 1 из условия
    assert is_correct_bracket_seq("{[()]}") is True
    # Пример 2 из условия
    assert is_correct_bracket_seq("()") is True


def test_empty_string():
    """Пустая строка (по условию считается правильной)"""
    assert is_correct_bracket_seq("") is True


def test_invalid_closing_bracket1():
    """Тесты на неверный тип закрывающей скобки"""
    # Неверный тип закрывающей скобки
    assert is_correct_bracket_seq("([)]") is False


def test_invalid_closing_bracket2():
    """Тесты на неверный тип закрывающей скобки"""
    # Неверный тип закрывающей скобки
    assert is_correct_bracket_seq("([)]") is False


def test_wrong_order():
    """Скобки в неправильном порядке"""
    assert is_correct_bracket_seq(")(]") is False
