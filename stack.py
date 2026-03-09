class Stack:
    def __init__(self):
        """Инициализация пустого стека"""
        self.items = []

    def is_empty(self):
        """Проверка стека на пустоту"""
        return len(self.items) == 0

    def push(self, item):
        """Добавляет элемент на вершину стека"""
        self.items.append(item)

    def pop(self):
        """Удаляет и возвращает верхний элемент"""
        if not self.is_empty():
            return self.items.pop()
        return None

    def peek(self):
        """Возвращает верхний элемент без удаления"""
        if not self.is_empty():
            return self.items[-1]
        return None

    def size(self):
        """Возвращает количество элементов"""
        return len(self.items)