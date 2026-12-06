
def minMoves( nums) -> int:
        largest = max(nums)
        moves = 0
        for num in nums:
            moves = moves + largest - num


        return moves    

        