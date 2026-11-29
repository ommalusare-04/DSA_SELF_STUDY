class Node:
    def __init__(self, value):
        self.data = value
        self.next = None

class Queue:
    def __init__(self):
        self.front =None
        self.rear = None

    def enqueue(self, new_node):
        if self.rear:
            self.rear.next = new_node
            self.rear = new_node
        else:
            self.front = new_node
            self.rear = new_node

    def dequeue(self):
        if self.front:
            temp = self.front
            self.front = self.front.next

            if self.front is None:
                self.rear = None

            print("Deleted:", temp.data)
        else:
            print("Queue is empty")

    def print(self):
        temp = self.front
        while temp:
            print(temp.data, end="  ")
            temp = temp.next

        print()

    def peek(self):
        if self.front is None:
            print("Empty Queue")
        else:
            print("Front:",self.front.data)

    def get_rear(self):
        if self.rear is None:
            print("Empty Queue")
        else:
            print("rear:",self.rear.data)

    def size_of(self):
        temp=self.front
        count=0
        while temp:
            count+=1
            temp=temp.next
        print("size is:",count)

    def is_empty(self):
        if self.front is None:
            print("empty queue")
        else:
            print("Not empty")

    def search(self,value):
        a=value
        temp=self.front
        while temp:
            if temp.data == a:
                print("found")
                return
            else:
                temp=temp.next
        print("not found")
q = Queue()

q.enqueue(Node(15))
q.enqueue(Node(25))
q.enqueue(Node(30))
q.enqueue(Node(45))
q.enqueue(Node(40))

print("Queue elements:")
q.print()

q.dequeue()
q.dequeue()

print("Queue after dequeue:")
q.print()

q.peek()
q.get_rear()
q.size_of()
q.is_empty()
q.search(30)
