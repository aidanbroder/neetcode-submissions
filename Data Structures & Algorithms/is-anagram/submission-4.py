class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_dict = {}
        t_dict = {}

        for s_let in s:
            s_dict[s_let] = s_dict.get(s_let, 0) + 1
        
        for t_let in t:
            t_dict[t_let] = t_dict.get(t_let, 0) + 1

        return s_dict == t_dict