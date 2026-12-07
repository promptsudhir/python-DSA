# so here Alice can eat only half of the candies, and only the unique ones

candyType = [1,1,2,2,3,3]

# different number means differnet type of candy

def solution(candyType):
    canEat = len(candyType)//2 # since she can only eat half of all the candies

    unique = [] # to store the unique candies

    for candies in candyType:
        if candies not in unique:
            unique.append(candies) # to get the unique candies

    if len(unique) < canEat:
        return len(unique)
    else: 
        return canEat

print(solution(candyType)) # output = 3 => [1,2],[1,3],[2,3]

# Explanation - The reason we are returning the shortest between unique and canEat is because she can only eat half of tha candies but if there are more uniques then she must only get the amount she is allowed to get. Suppose candyType = [1,2,3,4], here she can only eat 2, but there are 4 uniques, so our answer will be 2. but if candyType = [1,2,3,4,1,2], here the unique ones are = 4 ([1,2,3,4]) but she can only eat 3, so the answer will be 3
    

