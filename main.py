import random

class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self.is_empty():
            return self._items.pop()
        return None

    def peek(self):
        if not self.is_empty():
            return self._items[-1]
        return None

    def top(self):
        return self.peek()

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)

    def __str__(self):
        return str(self._items)


if __name__ == "__main__":
    student_variant = 4
    stack_size = student_variant * 5 + 50

    initial_stack = Stack()
    for _ in range(stack_size):
        random_number = random.randint(1, 1000)
        initial_stack.push(random_number)

    print(f"Початковий стек, який був створений ({initial_stack.size()}) елементів:") 
    print(initial_stack)                                                                                                                

    even_stack = Stack()
    odd_stack = Stack()

    while not initial_stack.is_empty():
        number = initial_stack.pop()
        if number % 2 == 0:
            even_stack.push(number)
        else:
            odd_stack.push(number)

    print(f"Стек з парними числами ({even_stack.size()}) елементів:")
    print(even_stack)
    print(f"Стек з непарними числами ({odd_stack.size()}) елементів:")
    print(odd_stack)