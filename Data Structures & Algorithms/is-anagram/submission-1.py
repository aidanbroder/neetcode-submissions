class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
            
        lets1, lets2 = {}, {}

        for l1 in s:
            if l1 not in lets1:
                lets1[l1] = 1
            else: 
                lets1[l1] += 1

        for l2 in t:
            if l2 not in lets2:
                lets2[l2] = 1
            else: 
                lets2[l2] += 1
            
        print(lets1)
        print(lets2)
        return lets1 == lets2