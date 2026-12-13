class Solution:
    def climbStairs(self, n: int) -> int:
        memo = [False]*(n+1)
        def climb(n):
            if n < 0:
                return 0
            if n <= 1:
                return 1
            if memo[n] != False:
                return memo[n]
            memo[n] = climb(n-1) + climb(n-2)
            return memo[n]
        return climb(n)