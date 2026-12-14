class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = [0]*(amount+1)
        if amount == 0:
            return 1
        for j in coins:
            for i in range(1, amount+1):
                cur = i - j
                if cur <= 0:
                    if i == j:
                        dp[i] += 1
                else:
                    dp[i] += dp[cur]
        return dp[-1]