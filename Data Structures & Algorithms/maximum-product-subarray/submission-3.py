class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        dp = [[nums[i], nums[i]] for i in range(len(nums))]
        best = nums[0]
        if len(nums) == 1:
            return nums[0]
        for i in range(1,len(nums)):
            curmin, curmax = dp[i-1]
            dp[i][0] = min(dp[i][0], dp[i][0] * curmin, dp[i][0] * curmax)
            dp[i][1] = max(dp[i][1], dp[i][1] * curmax, dp[i][1] * curmin)
            best = max(best, dp[i][0], dp[i][1])
        return best
                

