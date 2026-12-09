class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        sMap = {}
        for i, l in enumerate(s):
            if l not in sMap:
                sMap[l] = 0
            else:
                sMap[l] += 1
        
        tMap = {}
        for i, l in enumerate(t):
            if l not in tMap:
                tMap[l] = 0
            else:
                tMap[l] += 1
        
        return sMap == tMap