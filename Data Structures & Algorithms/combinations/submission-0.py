class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        self.res = []
        # i = curent number, lst = current list
        
        def dfs(i, lst):
            if len(lst) == k:
                self.res.append(lst.copy())
                return
            if i > n:
                return
            
            # choose to add i
            lst.append(i)
            dfs(i+1, lst)

            # choose to skip i
            lst.pop()
            dfs(i+1, lst)
        
        dfs(1, [])
        return self.res