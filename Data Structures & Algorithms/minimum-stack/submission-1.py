class MinStack:
    def __init__(self):
        self.stack = []
        self.min_ = float("inf")

    def push(self, val: int) -> None:
        if val < self.min_:
            self.min_ = val
        self.stack.append(val)

    def pop(self) -> None:
        val = self.stack.pop()
        if self.min_ == val:
            self.min_ = min(self.stack) if self.stack else float("inf")

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_