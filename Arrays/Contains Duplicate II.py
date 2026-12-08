# Given an integer array nums and an integer k, return true if there are two distinct indices i and j in the array such that nums[i] == nums[j] and abs(i - j) <= k.

# so here we have to locate the two numbers which are equal, and if the difference in the indices is less than equal to  k we return true else false

nums = [1,2,1,3]
k = 3

def solution(nums, k):
    seen = {} # to store the values 

    for i, num in enumerate(nums): # i is index and num is the value 
     # The enumerate() function in Python is used to iterate over an iterable while keeping track of both the index and the value

        if num in seen: # if num is already in seen, that means its a duplicate
            if abs(i - seen[num]) <= k: # if its a duplicate we check for the index difference

            # here i is the index of the duplicate num and seen[num] is from seen dictionary which we assign the first time we encounter every number 
                return True # return true if the condition satisfies

        seen[num]= i # if num is not in seen, which means when we encounter it the first time, we are creating key value pairs in seen, with key num and value its index 

        # when we encounter it the second time(if num in seen), we take the index of that duplicate num and subtract the index value of the first one which we create using seen[num] = i

    return False # return false if the condition not true 



        

print(solution(nums, k))