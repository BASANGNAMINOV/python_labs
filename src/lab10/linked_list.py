"""Функции для работы с односвязным списком."""


class Node:
    """Один узел односвязного списка."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def ll_from_list(values):
    """Создать связный список из обычного списка."""
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def ll_to_list(head):
    """Преобразовать связный список в обычный list."""
    result = []
    current = head
    while current is not None:
        result.append(current.value)
        current = current.next
    return result


def ll_length(head):
    """Посчитать количество узлов."""
    count = 0
    current = head
    while current is not None:
        count += 1
        current = current.next
    return count


def ll_prepend(head, value):
    """Добавить значение в начало и вернуть новую голову."""
    return Node(value, head)


def ll_append(head, value):
    """Добавить значение в конец и вернуть голову списка."""
    new_node = Node(value)
    if head is None:
        return new_node

    current = head
    while current.next is not None:
        current = current.next
    current.next = new_node
    return head


def ll_insert(head, idx: int, value):
    """Вставить значение по индексу от 0 до длины списка включительно."""
    if not isinstance(idx, int) or isinstance(idx, bool):
        raise TypeError("индекс должен быть целым числом")
    if idx < 0:
        raise IndexError("индекс вне диапазона")
    if idx == 0:
        return Node(value, head)

    current = head
    for _ in range(idx - 1):
        if current is None:
            raise IndexError("индекс вне диапазона")
        current = current.next

    if current is None:
        raise IndexError("индекс вне диапазона")

    current.next = Node(value, current.next)
    return head


def ll_remove(head, value):
    """Удалить первое вхождение value; если значения нет, вызвать ValueError."""
    if head is None:
        raise ValueError(f"значение {value!r} не найдено")

    if head.value == value:
        return head.next

    current = head
    while current.next is not None:
        if current.next.value == value:
            current.next = current.next.next
            return head
        current = current.next

    raise ValueError(f"значение {value!r} не найдено")


def ll_reverse(head):
    """Развернуть список на месте и вернуть новую голову."""
    previous = None
    current = head

    while current is not None:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node

    return previous


def ll_repr(head):
    """Вернуть строковое представление связного списка."""
    if head is None:
        return "None"

    parts = []
    current = head
    while current is not None:
        parts.append(f"[{current.value}]")
        current = current.next
    parts.append("None")
    return " -> ".join(parts)


if __name__ == "__main__":
    head = ll_from_list([1, 2, 3])
    print("Исходный список:", ll_repr(head))
    head = ll_prepend(head, 0)
    head = ll_append(head, 4)
    head = ll_insert(head, 2, 99)
    print("После изменений:", ll_repr(head))
    print("Длина:", ll_length(head))
    head = ll_remove(head, 99)
    print("После удаления:", ll_repr(head))
    head = ll_reverse(head)
    print("После разворота:", ll_repr(head))
