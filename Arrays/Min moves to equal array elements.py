
# in this question we find the maximum number in our array, the we subtract each number from the maximum and add the resultant values together

# suppose we want to find how many moves we have to make to make 3 and 5 equal
# we can either add 2 to 3 or subtract 2 from 5, in this case our resultant would be 2


nums = [2,3,4,5]

def solution( nums):
        largest = max(nums) # the largest value in array
        moves = 0 # to store the number of moves we make
        for num in nums:
            moves = moves + largest - num
            # everytime we encounter a number in our array, we subtarct that number from the largest and count it as our move


        return moves    


print(solution(nums))      