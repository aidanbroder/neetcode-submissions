class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        letters = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }   

        res = []

        def dfs(cur, i):
            if i >= len(digits):
                if cur and len(cur) == len(digits):
                    res.append(cur)
                return

            for j in range(i, len(digits)):
                for char in letters[digits[j]]:
                    new_cur = cur + char
                    dfs(new_cur, j + 1)
        
        dfs("", 0)
        return res