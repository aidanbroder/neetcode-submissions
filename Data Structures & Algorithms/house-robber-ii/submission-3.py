class Solution:
    def rob(self, nums: List[int]) -> int:
        
        def helper(houses):
            dp = [0] * len(houses)
            dp[0] = houses[0]

            for i in range(1, len(houses)):
                if i > 1:
                    dp[i] = max(houses[i] + dp[i-2], dp[i-1])
                else:
                    dp[i] = max(dp[i-1], houses[i])  
            
            return dp[-1]
        if len(nums) > 1:
            return max(helper(nums[1:]), helper(nums[:-1]))
        
        return nums[0]