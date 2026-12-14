class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        dp = list(cost) + [0]
        dp[0] = cost[0]
        dp[1] = cost[1]
        for i in range(len(dp)):
            dp[i] += min(dp[i-1], dp[i-2])
        print(dp)
        return dp[-1]

            