class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        seen = []
        dup = []
        for num in nums:
            if num not in seen:
                seen.append(num)
            else: dup.append(num)
        for num in nums:
            if num not in dup:
                return num        

              