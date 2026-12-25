class Solution:
    def isValid(self, s: str) -> bool:
        close_open = { ')': '(', ']': '[', '}' : '{'}
        stack = []
        for c in s:
            if c in close_open.values():
                stack.append(c)
            elif c in close_open.keys():
                if not stack:
                    return False
                expected = close_open[c]
                if stack.pop() != expected:
                    return False
        return not stack
        