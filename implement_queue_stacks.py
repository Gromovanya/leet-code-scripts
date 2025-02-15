class MyQueue:

    def __init__(self):
        self.queue = []
    def push(self, x: int) -> None:
        self.queue.append(x)
    def pop(self) -> int:
        elem = None
        if self.queue:
            elem = self.queue[0]
            self.queue = self.queue[1:]
        return elem
    def peek(self) -> int:
        elem = None
        if self.queue:
            elem = self.queue[0]
        return elem
    def empty(self) -> bool:
        return not self.queue



if __name__ == '__main__':
    my_queue = MyQueue()
    my_queue.push(1)
    my_queue.push(2)
    print(my_queue.queue)
    print(my_queue.peek())
    print(my_queue.pop())
    print(my_queue.empty())
    print(my_queue.queue)
