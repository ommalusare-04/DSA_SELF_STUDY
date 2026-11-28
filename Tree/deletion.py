class Node:
    def __init__(self,value):
        self.left=None
        self.data=value
        self.right=None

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
                    if temp.left == None:
                        temp.left=newnode
                        return
                    else:
                        temp=temp.left
                else:
                    if temp.right == None:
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

    def Preorder(self,rt):
        if rt is None:
            return
        else:
            print(rt.data,end=" ")
            self.Preorder(rt.left)
            self.Preorder(rt.right)

    def POstorder(self,rt):
            if rt is None:
                return
            else:
                self.POstorder(rt.left)
                self.POstorder(rt.right)
                
                print(rt.data,end=" ")

    def deleteNode(self,rt,value):
        if rt is None:
            return None
        if value < rt.data

        


    def get_successor(self,temp):
        temp=temp.right
        while temp.left is not None:
            temp=temp.left
        return temp

    
        

b=BST()
b.insert(Node(34))
b.insert(Node(56))
b.insert(Node(44))
b.insert(Node(4))
b.insert(Node(28))
b.insert(Node(3))
b.insert(Node(90))

print("Inorder Traversal")
b.Inorder(b.root)

print("\nPreorder Traversal")
b.Preorder(b.root)

print("\nPostorder Traversal")
b.POstorder(b.root)


