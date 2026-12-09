class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        
        def isPalindrome(w):
            l = 0
            r = len(w) - 1
            while l < r:
                if w[l] != w[r]:
                    return False
                l += 1
                r -= 1
                
            return True

        def dfs(cur, word, length):
            # print(f"{cur}, {word}, {length}")
            if len(s) == length:
                res.append(cur.copy())
                return
            
            for i in range(length, len(s)):
                partition = s[length:i + 1]
                if isPalindrome(partition):
                    cur.append(partition)
                    dfs(cur, partition, length + len(partition))
                    cur.pop()

        dfs([], s, 0)
        return res