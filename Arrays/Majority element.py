class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count = {}
        for num in nums:
            if num in count:
                count[num]+=1
            else: 
                count[num] = 1
        for counts in count:
            if count[counts] > len(nums)//2:
              return counts           