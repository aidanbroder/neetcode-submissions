class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        total = 0

        for c in tokens:
            if c == '+':
                stack.append(stack.pop() + stack.pop())

            elif c == '-':
                stack.append((stack.pop() - stack.pop()) * -1)

            elif c == '*':
                stack.append(stack.pop() * stack.pop())

            elif c == '/':
                num1 = stack.pop()
                num2 = stack.pop()
                stack.append(int(num2 / num1))

            else:
                stack.append(int(c))
        
        return stack.pop()

                