class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        subset = []

        def dfs(subset, total, i):
            if total == target:
                res.append(subset.copy())
                return

            while i < len(nums):
                num = nums[i]
                if total + num <= target:
                    subset.append(num)
                    total += num
                    dfs(subset, total, i)
                    subset.pop()
                    total -= num
                i += 1
            
            return
        
        dfs(subset, 0, 0)
        return res
                