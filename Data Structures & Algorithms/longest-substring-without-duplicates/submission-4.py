class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        right = 0
        longest = 0

        last_pos = {} # letter: index

        while right < len(s):
            curr_letter = s[right]

            if curr_letter in last_pos:
                if last_pos[curr_letter] >= left:
                    # found duplicate
                    longest = max(longest, right - left)
                    left = last_pos[curr_letter] + 1
                last_pos[curr_letter] = right
                
            else:
                last_pos[curr_letter] = right
            right += 1
        
        longest = max(longest, right - left)
        return longest