class Node:
    def __init__(self, data, priority):
        self.data = data
        self.priority = priority
        self.next = None


class PriorityQueue:
    def __init__(self):
        self.head = None

    def is_empty(self):
        if len(self.head)==0:
            print("empty Queue")
        else:
            print("not empty")

    def enqueue(self, data, priority):
        newnode = Node(data, priority)

        if self.head == None or priority < self.head.priority:
            newnode.next = self.head
            self.head = newnode
        else:
            temp = self.head

            while temp.next != None and temp.next.priority <= priority:
                temp = temp.next

            newnode.next = temp.next
            temp.next = newnode

    def dequeue(self):
        if self.is_empty():
            print("Priority Queue is empty")
            return

        temp = self.head
        self.head = self.head.next
        print("Deleted:", temp.data)

    def display(self):
        if self.is_empty():
            print("Priority Queue is empty")
            return

        temp = self.head
        while temp != None:
            print(temp.data, "Priority:", temp.priority)
            temp = temp.next


pq = PriorityQueue()

pq.enqueue(10, 3)
pq.enqueue(20, 1)
pq.enqueue(30, 2)

pq.display()
pq.dequeue()
pq.display()