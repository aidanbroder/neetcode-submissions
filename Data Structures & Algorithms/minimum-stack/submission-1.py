class MinStack:

    def __init__(self):
        self.stack = []
        self.min_vals = {}

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.stack) == 1:
            self.min_vals[1] = val
        else:
            self.min_vals[len(self.stack)] = min(self.min_vals[len(self.stack) - 1], val)


    def pop(self) -> None:
        self.min_vals.pop(len(self.stack))
        self.stack.pop()


    def top(self) -> int:
        return self.stack [-1]

    def getMin(self) -> int:
        return self.min_vals[len(self.stack)]
        
