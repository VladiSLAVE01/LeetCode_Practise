class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False

        number = x
        revers = 0
        while number:
            revers = revers * 10 + number%10
            number //=10

        return x == revers