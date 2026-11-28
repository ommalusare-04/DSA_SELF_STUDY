class Node:
    def __init__(self,value):
        self.right=None
        self.data=value
        self.left=None

class BST:
    def __init__(self):
        self.root=None

    def insert(self,newnode):
        if self.root == None:
            self.root=newnode
        else:
            temp=self.root
            while True:
                if newnode.data < temp.data:
                    if temp.left is None:
                        temp.left=newnode
                        return
                    else:
                        temp=temp.left
                else:
                    if temp.right is None:
                        temp.right=newnode
                        return
                    else:
                        temp=temp.right

    def Inorder(self,rt):
        if rt is None:
            return
        else:
            self.Inorder(rt.left)
            print(rt.data,end=" ")
            self.Inorder(rt.right)


    def High_and_low(self):
        temp=self.root
        if temp is None:
            print("Empty tree")
        while temp.left is not None:
            temp=temp.left
        print(f"mimimun:{temp.data}")

        temp=self.root
        while temp.right is not None:
            temp=temp.right
        print(f"maximum:{temp.data}")


    def score_above_50(self, rt):
        if rt is None:
            return 0
        count = 0
        if rt.data > 50:
            count = 1
        count += self.score_above_50(rt.left)
        count += self.score_above_50(rt.right)
        return count

    def search(self,key):
        temp=self.root
        if temp.data == key:
            return True
        elif key < temp.data:
            temp=temp.left
        else:
            temp=temp.right

        return False


    def sum_of_nodes(self,rt):
        
        if rt is None:
            return 0
        
        else:
            sum=rt.data
            sum=sum+self.sum_of_nodes(rt.left)
            sum=sum+self.sum_of_nodes(rt.right)
        return sum

    def lenght_of_Nodes(self,rt):
        if rt is None:
            return 0
        else:
            count=1
            count+=self.lenght_of_Nodes(rt.left)
            count+=self.lenght_of_Nodes(rt.right)
            return count

b=BST()
b.insert(Node(45))
b.insert(Node(78))
b.insert(Node(32))
b.insert(Node(89))
b.insert(Node(56))
b.insert(Node(92))
b.insert(Node(67))
b.insert(Node(34))
b.insert(Node(85))
b.insert(Node(73))
b.insert(Node(61))
b.insert(Node(98))

b.Inorder(b.root)
b.High_and_low()

c = b.score_above_50(b.root)
print(f"count of nodes greater than 50:{c}")

if b.search(88):
    print("Found")
else:
    print("Not Found")

sum=b.sum_of_nodes(b.root)
len=b.lenght_of_Nodes(b.root)
print("Average:",sum/len)
