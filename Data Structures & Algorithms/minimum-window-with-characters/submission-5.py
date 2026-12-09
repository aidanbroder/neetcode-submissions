class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l, r = 0, 0
        min_sub = None
        t_counts = {}
        sub_counts = {}

        if len(t) > len(s):
            return ""

        # build t_counts:
        for c in t:
            t_counts[c] = t_counts.get(c, 0) + 1

        def isSub(s_dict, t_dict):
            for c in t_dict:
                if s_dict.get(c, 0) < t_dict[c]:
                    return False

            return True

        # grow the window until we find a match, then shrink from left until match is no longer valid
        # shift both pointers right if not valid
        if len(s) > 0:
            sub_counts[s[0]] = 1
            
        while l < len(s) - len(t) + 1:
            if isSub(sub_counts, t_counts):
                if min_sub is None or r - l + 1 < min_sub[1] - min_sub[0] + 1:
                    min_sub = [l, r]
                    if r - l + 1 == len(t):
                        return s[l:r+1]
                    sub_counts[s[l]] -= 1
                    l += 1
            
            # expand if we haven't found sub yet
            elif min_sub is None:
                r += 1
                if r >= len(s):
                    return ""
                sub_counts[s[r]] = sub_counts.get(s[r], 0) + 1
            
            # if we have found a sub but this isn't a sub
            else:
                sub_counts[s[l]] -= 1                
                if sub_counts[s[l]] == 0:
                    sub_counts.pop(s[l])

                l += 1
                if r < len(s) - 1:
                    r += 1
                    sub_counts[s[r]] = sub_counts.get(s[r], 0) + 1
                
        
        return s[min_sub[0]:min_sub[1] + 1]

    

