class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        for pos, num in enumerate(nums):
            if num in nums[pos + 1:]:
                return True
        return False
         