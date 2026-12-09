class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        
        l, r = 0, 0
        cur = 0
        res = len(nums) + 1

        while r < len(nums):
            # not at target --> expand right
            while cur < target and r < len(nums):
                cur += nums[r]
                r += 1
            
            # hit target, shrink from left
            while cur >= target and l < r:
                res = min(res, r - l)
                cur -= nums[l]
                l += 1
        
        while cur >= target and l < r:
                res = min(res, r - l + 1)
                cur -= nums[l]
                l += 1
        
        if res > len(nums):
            res = 0

        return res
                