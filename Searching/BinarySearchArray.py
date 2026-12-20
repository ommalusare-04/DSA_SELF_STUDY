arr=[12,13,14,56,67,89,90]
key=int(input("enter the number gto find:"))
low=0
high=len(arr)-1
while low <= high:
    mid=(low+high)//2
    if arr[mid]==key:
        print("Found")
        break
    elif arr[mid] < key:
        low=mid+1
    else:
        high=mid-1
    
else:
    print("not found")