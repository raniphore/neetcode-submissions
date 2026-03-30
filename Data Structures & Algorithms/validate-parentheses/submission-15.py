class Solution:
    def isValid(self, s: str) -> bool:
        close_to_open = {")": "(", "}": "{", "]": "["}
        stack = []
        for i in s:
            if i not in close_to_open:
                stack.append(i)
            else:
                if stack:
                    if close_to_open[i] != stack[-1]:
                        return False
                    stack.pop(-1)
                else:
                    return False
        return True if not stack else False
        