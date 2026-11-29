
from collections import deque

lst = deque([])

lst.append(100)
lst.append(200)
lst.append(455)
lst.appendleft(67)

print(lst)

lst.pop()       # Removes last element
print(lst)

lst.popleft()   # Removes first element
print(lst)
