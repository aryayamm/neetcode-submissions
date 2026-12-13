class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [float("inf")]*(amount+1)
        dp[0] = 0
        for i in range(1, amount+1):
            for j in coins:
                cur = i - j
                if cur < 0:
                    continue
                dp[i] = min(dp[i],dp[cur]+1)
        if dp[-1] == float("inf"):
            return -1
        return dp[-1]
