class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        for index in range((n >> 1) + 1):
            if s[index] == s[-index - 1]:
                return index

        return -1
