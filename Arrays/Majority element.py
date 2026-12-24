

nums =[2,3,6,8]



def majorityElement(nums):
        count = {}
        for num in nums:
            if num in count:
                count[num]+=1
            else: 
                count[num] = 1
        for counts in count:
            if count[counts] > len(nums)//2:
               return counts           
        return counts

print(majorityElement(nums))            