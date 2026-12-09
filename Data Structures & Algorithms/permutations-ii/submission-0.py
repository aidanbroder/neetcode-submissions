class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        self.res = []
        mapping = {}
        
        def dfs(candidates, cur):
            if len(cur) == len(nums) and tuple(cur) not in mapping:
                self.res.append(cur.copy())
                mapping[tuple(cur)] = 1
                return
            
            for i in range(len(candidates)):
                # add candidates[i]
                cur.append(candidates[i])
                new = candidates[:i]
                if i < len(nums) - 1:
                    new.extend(candidates[i+1:])
                dfs(new, cur)

                # don't add candidates[i]
                cur.pop()
        
        dfs(nums, [])
        return self.res