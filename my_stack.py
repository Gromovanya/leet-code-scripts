class MyStack:

    def __init__(self):
        self.stack = []

    def push(self, x: int) -> None:
        self.stack.append(x)
    def pop(self) -> int:
        top_elem = None
        if self.stack:
            top_elem = self.stack[-1]
            self.stack = self.stack[:len(self.stack) - 1]
        return top_elem
    def top(self) -> int:
        top_elem = None
        if self.stack:
            top_elem = self.stack[-1]
        return top_elem
    def empty(self) -> bool:
        return not bool(self.stack)

my_stack = MyStack()
my_stack.push(1)
my_stack.push(2)
print(my_stack.stack)
print(my_stack.top())
print(my_stack.pop())
print(my_stack.empty())
print(my_stack.stack)
