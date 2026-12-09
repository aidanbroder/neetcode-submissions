class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        subset = []
        res = []

        def dfs(subset, total, start):
            if total == target:
                res.append(subset.copy())
                return

            i = start
            while i < len(candidates):
                num = candidates[i]
                if total + num <= target:
                    # choosing to add nums[i]
                    subset.append(num)
                    dfs(subset, total + num, i + 1)

                    # not adding nums[i]
                    subset.pop()

                    while i < len(candidates) - 1 and num == candidates[i+1]:
                        i += 1

                i += 1
            
        dfs(subset, 0, 0)
        return res