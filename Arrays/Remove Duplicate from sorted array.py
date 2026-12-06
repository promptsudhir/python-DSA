class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        dup = []
        k = 0
        for num in nums:
            if num not in dup:
                dup.append(num)
        k = len(dup)
        nums[:k] = dup

        return k