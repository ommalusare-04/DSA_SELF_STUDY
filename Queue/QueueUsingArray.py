class Queue:
    def __init__(self):
        self.item=[]

    def is_empty(self):
        if len(self.item)==0:
            print("Queue is Empty")
            return
        print("Not Empty")

    def enqueue(self,item):
        self.item.append(item)

    def dequeue(self):
        if len(self.item)==0:
            print("Empty queue,cannot Dequeue")
            return
        x=self.item.pop(0)
        print(f"DEqueued:{x}")

    def front(self):
        if len(self.item)==0:
            print("Empty Queue")
            return
        a=self.item[0]
        print(f"Front:{a}")

    def rear(self):
        if len(self.item)==0:
            print("Empty Queue")
            return
        a=self.item[-1]
        print(f"rear:{a}")

    def size(self):
        print(f"size is:{len(self.item)}")

    def display(self):
        if len(self.item)==0:
            print("Queue is Empty")
            return
        print("Queue Elements:",self.item)


queue=Queue()
queue.enqueue(34)
queue.enqueue(44)
queue.enqueue(12)
queue.size()
queue.dequeue()
queue.front()
queue.display()
queue.rear()
queue.is_empty()

