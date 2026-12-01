class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        dup_list = nums
        for num in nums:
            if num == target:
                return nums.index(num)
            else:
                dup_list.append(target)
                dup_list.sort()
                return dup_list.index(target)    