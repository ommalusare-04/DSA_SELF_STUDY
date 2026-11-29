from collections import deque
class StackUsingQueue:
    def __init__(self):
        self.queue=deque()

    def push(self,item):
        self.queue.append(item)
        for _ in range(len(self.queue)-1):
            self.queue.append(self.queue.popleft())

    def pop(self):
        if len(self.queue)== 0:
            print("empty queue")
            return
        x=self.queue.popleft()
        print("popped:",x)

    def peek(self):
        if len(self.queue)== 0:
            print("empty queue")
            return
        print(self.queue[0])

    def is_empty(self):
        if len(self.queue)==0:
            print("empty queue")
            return
        print("Not empty")

    def size(self):
        print(len(self.queue))

    def display(self):
        if len(self.queue)==0:
            print("empty stack")
            return
        print(self.queue)
s=StackUsingQueue()
s.push(100)
s.push(200)
s.push(300)
s.push(400)
s.display()

s.pop()
s.display()

s.peek()
s.is_empty()