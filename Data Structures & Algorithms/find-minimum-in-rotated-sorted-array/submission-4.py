class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        res = float('inf')
        res = min(nums[l], nums[r])

        while l <= r:
            mid = (r + l) // 2
            res = min(res, nums[mid], nums[l], nums[r])

            # left portion is sorted --> chop it off
            if nums[mid] >= nums[l]:
                l = mid + 1
                #if l < len(nums):
                   # res = min(res, nums[l])
            else:
                r = mid - 1
                #if r < len(nums):
                  #  res = min(res, nums[r])

        return res