def partition(nums, low, high):
    pivot = nums[low]
    i = low
    j = high

    while i < j:
        # Move i forward until an element greater than pivot is found
        while nums[i] <= pivot and i <= high - 1:
            i += 1
        # Move j backward until an element smaller than pivot is found
        while nums[j] >= pivot and j >= low + 1:
            j -= 1

        # Swap misplaced elements
        if i < j:
            nums[i], nums[j] = nums[j], nums[i]

    # Place pivot at its correct position
    nums[low], nums[j] = nums[j], nums[low]
    return j

def quick_sort(nums, low, high):
    if low < high:
        # Get pivot's correct position
        p_index = partition(nums, low, high)
        # Sort left part
        quick_sort(nums, low, p_index - 1)
        # Sort right part
        quick_sort(nums, p_index + 1, high)

nums = [12, 32, 2, 34, 5, 65, 8]
quick_sort(nums, 0, len(nums) - 1)
print("Sorted array:", nums)
