class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_counts = {}
        curr_counts = {}

        for c in s1:
            s1_counts[c] = s1_counts.get(c, 0) + 1

        if len(s1) > len(s2):
            return False

        for i in range(len(s1)):
            curr_counts[s2[i]] = curr_counts.get(s2[i], 0) + 1
        
        if curr_counts == s1_counts:
            return True

        for i in range(len(s2) - len(s1)):
            c_old = s2[i]
            curr_counts[c_old] -= 1
            if curr_counts[c_old] <= 0:
                curr_counts.pop(c_old)
            
            c_new = s2[i + len(s1)]
            curr_counts[c_new] = curr_counts.get(c_new, 0) + 1
            if curr_counts == s1_counts:
                return True
        
        return False


