class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        nums = []
        for row in matrix:
            nums.extend(row)
        
        l, r = 0, len(nums) - 1

        mid = r - l // 2
        print(nums)
        
        while l < r:
            mid = r - l // 2
            if nums[mid] == target:
                return True
            elif nums[mid] < target:
                l = mid + 1
            else:
                r = mid - 1
        print(f"{l}, {r}")
        mid = r - l // 2
        return nums[mid] == target