num=int(input("enter the number of elements you wany:"))
arr=[]
for i in range(num):
    item=int(input("enter the numbers:"))
    arr.append(item)


print(arr)
key=int(input("enter the key:"))
for i in range(len(arr)):
    if arr[i]==key:
        print(f"found {key} at position {i+1}")
        break
else:
    print("not found")

