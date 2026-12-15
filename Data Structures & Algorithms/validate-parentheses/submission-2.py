class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {"[": "]","{": "}", "(": ")"}
        stack = []
        for char in s:
            if char in pairs:
                stack.append(pairs[char])
            else:
                if len(stack) == 0:
                    return False
                if stack.pop() != char:
                    return False
        return len(stack) == 0