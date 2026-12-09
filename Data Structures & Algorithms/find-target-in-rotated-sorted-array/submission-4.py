class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            if nums[l] == target:
                return l
            
            if nums[r] == target:
                return r
            
            m = (l + r) // 2
            
            if nums[m] == target:
                return m
            
            # in sorted portion
            if nums[l] < nums[m]:
                if nums[l] <= target <= nums[m]:
                    r = m - 1
                else:
                    l = m + 1
            else:
                if target > nums[l] or target < nums[m]:
                    r = m - 1
                else: 
                    l = m + 1
                    
        return -1