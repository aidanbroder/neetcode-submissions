class Solution:
    def isPalindrome(self, s: str) -> bool:
        # indexes
        start = 0
        end = len(s) - 1
        
        while start < end:
            # skip non alpha numeric
            while (not s[start].isalnum()) and start < len(s) - 1:
                start += 1

            while (not s[end].isalnum()) and end > 0:
                end -= 1

            if (s[start].isalpha() or s[start].isdigit()) and s[start].lower() != s[end].lower():
                print(s[start])
                print(s[end])
                return False
            
            start += 1
            end -= 1

        return True