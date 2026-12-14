class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = [[prices[0],0]]*len(prices)
        #let dp[0] = smolest price
        #let dp[1] = largest profit
        for i in range(1,len(prices)):
            x = min(dp[i-1][0], prices[i])
            y = max(prices[i] - dp[i-1][0], dp[i-1][1])
            dp[i] = [x,y]
        print(dp)
        return dp[-1][1]