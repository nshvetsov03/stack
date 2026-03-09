from stack import Stack


def test_stack():
    s = Stack()

    # Проверка пустого стека
    assert s.is_empty() == True
    assert s.size() == 0

    # Добавляем элементы
    s.push(1)
    s.push(2)
    s.push(3)

    # Проверка размера
    assert s.size() == 3

    # Проверка peek (не удаляет)
    assert s.peek() == 3
    assert s.size() == 3

    # Проверка pop (удаляет)
    assert s.pop() == 3
    assert s.size() == 2
    assert s.pop() == 2
    assert s.pop() == 1

    # Стек снова пустой
    assert s.is_empty() == True

    print('Тест завершен!')


if __name__ == '__main__':
    test_stack()