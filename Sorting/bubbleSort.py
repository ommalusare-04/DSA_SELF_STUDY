nums = [12, 21, 23, 45, 66, 54, 3, 12, 90]
n = len(nums)
for i in range(n-1, 0, -1):
    for j in range(0, i):
        if nums[j] > nums[j+1]:
            temp = nums[j]
            nums[j] = nums[j+1]
            nums[j+1] = temp

print(nums)
