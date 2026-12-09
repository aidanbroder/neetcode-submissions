class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def dfs(candidates, cur):
            if not candidates:
                res.append(cur.copy())
                return
            
            for i in range(len(candidates)):
                num = candidates[i]
                candidates.remove(num)
                cur.append(num)

                dfs(candidates, cur)

                cur.pop()
                candidates.insert(i, num)
                
        dfs(nums, [])
        return res