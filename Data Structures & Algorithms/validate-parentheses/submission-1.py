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
                if not stack or stack[-1] != d[paren]:
                    return False
                stack.pop()
            else:
                stack.append(paren)
        
        return True if not stack else False