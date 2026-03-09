from stack import Stack


def is_balanced(text):
    """Проверяет сбалансированность скобок"""

    # Пары скобок
    pairs = {')': '(', ']': '[', '}': '{'}
    opening = set(pairs.values())

    stack = Stack()

    for char in text:
        if char in opening:
            # Открывающая скобка — кладём в стек
            stack.push(char)

        elif char in pairs:
            # Закрывающая скобка — проверяем пару
            if stack.is_empty():
                return False  # Нет открывающей

            top = stack.pop()
            if top != pairs[char]:
                return False  # Не та пара

    # Если стек пуст — все скобки закрыты
    return stack.is_empty()


def check_brackets(text):
    """Выводит результат проверки"""
    if is_balanced(text):
        print('«Сбалансированно»')
    else:
        print('«Несбалансированно»')


# Тесты
if __name__ == '__main__':
    # Сбалансированные
    check_brackets('(((([{}]))))')
    check_brackets('[([])((([[[]]])))]{()}')
    check_brackets('{{[()]}}')

    # Несбалансированные
    check_brackets('}{}')
    check_brackets('{{[(])]}}')
    check_brackets('[[{())}]')