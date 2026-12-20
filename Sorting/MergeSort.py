
def merge_array(left, right):
    result = []
    i, j = 0, 0
    n, m = len(left), len(right)

    while i < n and j < m:
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    # Add remaining elements from left array
    if i < n:
        while i < n:
            result.append(left[i])
            i += 1
    # Add remaining elements from right array
    if j < m:
        while j < m:
            result.append(right[j])
            j += 1

    return result


def merge_sort(nums):
    if len(nums) <= 1:
        return nums
    
    mid = len(nums) // 2

    left = nums[:mid]
    right = nums[mid:]

    # Recursively sort both halves
    left = merge_sort(left)
    right = merge_sort(right)

    # Merge sorted arrays
    return merge_array(left, right)

nums = [12, 21, 23, 45, 66, 54, 3, 12, 90]
print("Sorted Array:", merge_sort(nums))
