class PriorityQueue:
    def __init__(self):
        self.queue = []

    def is_empty(self):
        if len(self.queue) == 0:
            print("empty queue")
        else:
            print("not empty")

    def enqueue(self, data, priority):
        self.queue.append([data, priority])

    def dequeue(self):
        if len(self.queue)==0:
            print("Priority Queue is empty")
            return

        highest = 0

        for i in range(1, len(self.queue)):
            if self.queue[i][1] < self.queue[highest][1]:
                highest = i

        x = self.queue.pop(highest)
        print("Deleted:", x[0])

    def display(self):
        if len(self.queue)==0:
            print("Priority Queue is empty")
            return

        for i in self.queue:
            print(i[0], "Priority:", i[1])


pq = PriorityQueue()

pq.enqueue(10, 3)
pq.enqueue(20, 1)
pq.enqueue(30, 2)

pq.display()
pq.dequeue()
pq.display()