class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        stack = []
        delCountStack = []
        res = []

        while temperatures:
            if not stack:
                res.append(0)
                stack.append(temperatures.pop())
                delCountStack.append(0)
                continue

            delCount = 0
            if temperatures[-1] >= stack[-1]:
                while temperatures[-1] >= stack[-1]:
                    delCount += delCountStack.pop() + 1
                    stack.pop()
                    if not stack:
                        res.append(0)
                        delCountStack.append(0)
                        stack.append(temperatures.pop())
                        break
                else:
                    stack.append(temperatures.pop())
                    res.append(delCount + 1)
                    delCountStack.append(delCount)
            else:
                stack.append(temperatures.pop())
                delCountStack.append(delCount)
                res.append(delCount + 1)

        res.reverse()
        return res