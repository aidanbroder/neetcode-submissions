class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        open_chars = ['(', '{', '[']
        closed_chars = [')', '}', ']']
        for c in s:
            if c in open_chars:
                stack.append(c)
            else:
                if len(stack) > 0 and stack[-1] == open_chars[closed_chars.index(c)]:
                    stack.pop()
                else:
                    return False
        return len(stack) == 0