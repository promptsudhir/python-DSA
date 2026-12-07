# we will use the two pointer approach

height = [1,8,6,2,5,4,8,3,7]

def solution(height):

    # so here the water level is equal to the height of the containerwall multiplied by the distance between the container walls 

    # the size of the wall we wanna use is the smallest of the two walls, because the smaller wall decides the level of water to be stored, as water will overflow if it exceedes the smaller wall

    # and the width is the distance between the walls
    # so the waterlevel = length of the smallest wall * distance between the walls

    # we will use two pointers, one at the start and other at the end, those are gonna be our two walls, and if the left one is shorter we move it further and if the right one is shorter we move it forward 

    # we store the waterlevel everytime the pointers move and return the max value


    maxwater = 0   # to store the maxvalue, we assume it 0 at first and keep updating as we find larger values
    left = 0     # left pointer
    right = len(height)-1   # right pointer


    while(left<right):
        min_height = min(height[left],height[right]) # comparing the walls and finding the smaller one which decides the waterlevel
        width = right - left # width of the container

        currentwater = min_height*width 


        # now everytime we find the currentwater, we compare it with our maxwater, and store the maximum of the two as our maxwater

        maxwater = max(currentwater,maxwater)



        if height[left] < height[right]: # to move the pointers forward and backward
            left+=1
        else :
            right-=1


    return maxwater             



print(solution(height))
