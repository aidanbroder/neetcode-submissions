class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        def dfs(cur, i):
            if i >= len(nums):
                res.append(cur.copy())
                return
            
            # choose to include nums[i]
            cur.append(nums[i])
            dfs(cur, i + 1)

            # choose NOT to include nums[i]
            cur.pop()
            while i+1 < len(nums) and nums[i] == nums[i+1]:
                i += 1
            dfs(cur, i + 1)
            
        
        dfs([], 0)
        return res