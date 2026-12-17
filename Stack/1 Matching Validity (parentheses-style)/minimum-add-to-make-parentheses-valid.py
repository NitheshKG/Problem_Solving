class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        stack = []
        mapping = {
            '(': ')',
            '[': ']',
            '{': '}'
        }
        
        for i in s:
            if i in '([{':
                stack.append(i)
            else:
                if stack and stack[-1] == "(":
                    stack.pop()
                else:
                    stack.append(i)

        return len(stack)

# --------------------------------------------------------------------------------
# Next Solution Version
# --------------------------------------------------------------------------------

class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        stack = []
        mapping = {")": "("}

        for i in s:
            if i == '(':
                stack.append(i)
            else:
                if stack and stack[-1] == mapping[i]:
                    stack.pop()
                else:
                    stack.append(i)

        return len(stack)