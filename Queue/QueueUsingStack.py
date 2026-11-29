
class QueueUsingStack:
    def __init__(self):
        self.st1=[]
        self.st2=[]

    def push(self,x):
        while self.st1:
            self.st2.append(self.st1.pop())
        self.st1.append(x)
        while self.st2:
            self.st1.append(self.st2.pop())

    def pop(self):
        if not self.st1:
            print("Queue is Empty")
            return
        top=self.st1.pop()
        print("popped:",top)

    def peek(self):
        if not self.st1:
            print("Queue is Empty")
            return
        print("Front element:",self.st1[-1])

    def is_empty(self):
        if not self.st1:
            print("Queue is Empty")
        else:
            print("Queue is not Empty")

    def display(self):
        if not self.st1:
            print("Queue is Empty")
            return
        print("Queue:",self.st1)


s=QueueUsingStack()

s.push(90)
s.push(20)
s.push(30)

s.display()
s.peek()
s.is_empty()

s.pop()
s.display()
