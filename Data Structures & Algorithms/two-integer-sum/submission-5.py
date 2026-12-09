class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indeces = {}

        for i, n in enumerate(nums):
            indeces[n] = i

        for i, num in enumerate(nums):
            if target - num in nums[i+1:]:
                return [i, indeces[target - num]]


        