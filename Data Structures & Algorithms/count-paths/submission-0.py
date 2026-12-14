class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[0]*n for i in range(m)]
        for i in range(m):
            for j in range(n):
                if j-1 < 0 or i-1 < 0:
                    dp[i][j] = 1
                else:
                    dp[i][j] = dp[i-1][j] + dp[i][j-1]
        for i in dp:
            print(i)
        return dp[-1][-1]