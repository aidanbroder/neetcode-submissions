class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def dfs(open_count, s):
            if len(s) == n * 2:
                res.append(s)
                return

            # choose to add open
            if open_count < n:
                dfs(open_count + 1, s + "(")

            # choose to add closed
            closed = len(s) - open_count
            if closed < open_count:
                dfs(open_count, s + ")")

        dfs(0, "")
        return res