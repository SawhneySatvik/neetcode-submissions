class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for token in tokens:
            if token not in "+-*/":
                stack.append(token)
            else:
                b = int(stack.pop())
                a = int(stack.pop())
                if token == '+':
                    stack.append(str(a+b))
                elif token == '-':
                    stack.append(str(a-b))
                elif token == '*':
                    stack.append(str(a*b))
                elif token == '/':
                    stack.append(str(int(a / b)))
        
        return int(stack[-1])