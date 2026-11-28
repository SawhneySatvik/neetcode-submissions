class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        d = {
            '}' : '{',
            ']' : '[',
            ')' : '('
        }

        for paren in s:
            if paren in d:
                if stack and stack[-1] == d[paren]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(paren)
        
        return True if not stack else False