"""Функции для работы со стеком, очередью и скобочными последовательностями."""

from collections import deque


def stack_push(st, item):
    """Добавить item на вершину стека."""
    st.append(item)


def stack_pop(st):
    """Снять и вернуть верхний элемент стека."""
    if not st:
        raise IndexError("стек пуст")
    return st.pop()


def stack_peek(st):
    """Вернуть верхний элемент без удаления или None, если стек пуст."""
    if not st:
        return None
    return st[-1]


def stack_is_empty(st):
    """Проверить, пуст ли стек."""
    return not st


def queue_enqueue(q, item):
    """Добавить item в конец очереди."""
    q.append(item)


def queue_dequeue(q):
    """Взять и вернуть первый элемент очереди."""
    if not q:
        raise IndexError("очередь пуста")
    return q.popleft()


def queue_peek(q):
    """Вернуть первый элемент без удаления или None, если очередь пуста."""
    if not q:
        return None
    return q[0]


def queue_is_empty(q):
    """Проверить, пуста ли очередь."""
    return not q


def is_balanced(s: str) -> bool:
    """Проверить правильность скобок (), [] и {}; остальные символы игнорируются."""
    pairs = {')': '(', ']': '[', '}': '{'}
    opening = set(pairs.values())
    st = []

    for char in s:
        if char in opening:
            st.append(char)
        elif char in pairs:
            if not st or st.pop() != pairs[char]:
                return False

    return not st


if __name__ == "__main__":
    stack = []
    stack_push(stack, 10)
    stack_push(stack, 20)
    print("Стек:", stack)
    print("Верхний элемент:", stack_peek(stack))
    print("Удалён:", stack_pop(stack))

    queue = deque()
    queue_enqueue(queue, "Аня")
    queue_enqueue(queue, "Боря")
    print("Первый в очереди:", queue_peek(queue))
    print("Получили:", queue_dequeue(queue))

    print("([]{}) ->", is_balanced("([]{})"))
    print("([)] ->", is_balanced("([)]"))
