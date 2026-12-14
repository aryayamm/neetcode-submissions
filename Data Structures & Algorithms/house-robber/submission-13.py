class Solution:
    def rob(self, nums: List[int]) -> int:
        dp = [0]*len(nums)
        if len(dp) == 1:
            return nums[0]
        elif len(dp) == 2:
            return max(nums[-1], nums[-2])
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])
        for i in range(2, len(dp)):
            dp[i] = max(dp[i-1], nums[i]+dp[i-2])
        print(dp)
        return max(dp[-1], dp[-2])