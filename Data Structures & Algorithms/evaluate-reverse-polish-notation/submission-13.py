class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operand1 = None
        operand2 = None
        total = 0
        stack = []

        while tokens:
            char = tokens.pop(0)
            if char.isnumeric() or (len(char) > 1 and char[1:].isnumeric()):
                stack.append(int(char))
            else:
                operand2 = stack.pop()
                operand1 = stack.pop()
                if char == "+":
                    total = operand1 + operand2
                elif char == "-":
                    total = operand1 - operand2
                elif char == "*":
                    total = operand1 * operand2
                elif char == "/":
                    total = int(operand1 / operand2)

                stack.append(total)
        return stack[0]