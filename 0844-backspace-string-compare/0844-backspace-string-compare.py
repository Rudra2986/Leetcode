class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def build(string: str) -> list:
            stack = []
            for char in string:
                if char != '#':
                    stack.append(char)
                elif stack:  # Only pop if the stack is not empty
                    stack.pop()
            return stack

        return build(s) == build(t)
