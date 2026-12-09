class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for pos, num in enumerate(nums):
            for pos2, num2 in enumerate(nums[pos + 1:]):
                if num + num2 == target:
                    return [pos, pos2 + pos + 1]
        