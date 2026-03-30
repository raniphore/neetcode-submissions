class Solution:
    def isValid(self, s: str) -> bool:
        stack_open = []
        stack_closed = []
        bracket_map = {")": "(", "}": "{", "]": "["}
        for b in s:
            if b in ("({["):
                stack_open.append(b)
            elif b in (")}]") and stack_open:
                top_stack = stack_open.pop()
                if top_stack != bracket_map[b]:
                    return False
            else:
                return False
        return len(stack_open) == 0
        

        