nums=[12,21,23,45,66,54,3,12,90]
n=len(nums)
for i in range(1,n):
    key=nums[i]
    j=i-1
    while j>=0 and nums[j]>key:
        nums[j+1]=nums[j]
        j=j-1
    nums[j+1]=key

print(nums)