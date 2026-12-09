class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freqs = {}
        l, r = 0, 0
        max_freq = 0
        longest = 0

        while r < len(s):
            freqs[s[r]] = freqs.get(s[r], 0) + 1
            max_freq = max(freqs[s[r]], max_freq)

            if (r - l + 1) - max_freq <= k:
                longest = max(r - l + 1, longest)
                r += 1
            else: 
                freqs[s[l]] -= 1
                l += 1
                r += 1

        
        return longest

        