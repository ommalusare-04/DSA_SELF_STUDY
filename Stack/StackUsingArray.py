
class Stack:
    def __init__(self):
        self.item=[]

    def is_empty(self):
        print("stack is empty:")
        print(len(self.item) == 0)

    def push(self,item):
        self.item.append(item)

    def pop(self):
        if len(self.item) == 0:
            print("Cannot pop, Empty stack")
            return  # Stop execution if stack is empty

        x=self.item.pop()
        print(f"popped:{x}")

    def top(self):
        if len(self.item) == 0:
            print("Cannot top, Empty stack")
            return  # Stop execution if stack is empty

        print(self.item[-1])

    def size(self):
        print("size of stack:",len(self.item))


stack=Stack()
stack.push(89)
stack.push(34)
stack.pop()
stack.is_empty()
stack.size()
