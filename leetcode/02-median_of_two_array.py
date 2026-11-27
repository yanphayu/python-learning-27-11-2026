def median_of_two_array(nums1, nums2):
    nums = nums1 + nums2
    nums.sort()
    middle = len(nums) // 2
    if len(nums) % 2 == 0:
        return float((nums[middle - 1] + nums[middle]) / 2)
    else:
        return float(nums[middle])


print(
    median_of_two_array([1, 2, 3, 4, 5], [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17])
)
