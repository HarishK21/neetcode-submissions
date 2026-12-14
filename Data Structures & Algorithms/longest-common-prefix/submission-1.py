class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = strs[0]
        for s in strs:
            i = 0
            while i < len(s) and i < len(prefix) and s[i] == prefix[i]:
                i = i + 1

            prefix = prefix[:i]
        return prefix