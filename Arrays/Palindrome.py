class Solution:
    def isPalindrome(self, x: int) -> bool:
        reversed = 0
        original_num = x
        verdict = None
        while x > 0:
            digit = x % 10
            reversed = reversed * 10 + digit
            x = x // 10
        if original_num == reversed:
            verdict = True
        else : verdict = False 

        return verdict          