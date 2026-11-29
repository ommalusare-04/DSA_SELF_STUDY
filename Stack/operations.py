
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class stack:
    def __init__(self):
        self.top = None

    def isEmpty(self):
        return self.top == None

    # Insert element at top
    def push(self, data):
        newnode = Node(data)
        newnode.next = self.top
        self.top = newnode

    # Display all elements
    def print(self):
        if self.top is None:
            print("Empty Stack")
            return

        temp = self.top
        while temp:
            print(temp.data)
            temp = temp.next

    # Delete element from top
    def pop(self):
        if self.isEmpty():
            print("Empty Stack")
        else:
            temp = self.top
            print("Popped:", temp.data)
            self.top = self.top.next
            temp = None

    # Display top element
    def peek(self):
        if self.isEmpty():
            print("Empty Stack")
        else:
            print("Top element:", self.top.data)

    # Count total elements
    def size(self):
        count = 0
        temp = self.top

        while temp:
            count += 1
            temp = temp.next

        print("Stack size:", count)

    # Search element
    def search(self, value):
        a=value
        temp = self.top
        pos = 1

        while temp:
            if temp.data == a:
                print("Found at position:", pos)
                return

            temp = temp.next
            pos += 1

        print("Not found")

    # Delete all elements
    def clear(self):
        self.top = None
        print("Stack cleared")


s = stack()

s.push(10)
s.push(18)
s.push(9)
s.push(10)

print("Elements are:")
s.print()

s.pop()

print("After pop:")
s.print()

s.peek()
s.size()
s.search(18)

s.clear()
s.print()
