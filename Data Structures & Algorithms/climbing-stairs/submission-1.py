class Solution:
    def climbStairs(self, n: int) -> int:
        prev1 = 1
        prev2 = 2
        total = 0
        if n <= 2:
            return n

        for i in range(n - 2):
            total = prev1 + prev2
            temp = prev1
            prev1 = prev2
            prev2 = total
        
        return total