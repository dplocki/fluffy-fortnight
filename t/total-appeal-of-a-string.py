class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last = {}
        result = 0

        for index, letter in enumerate(s):
            result += (index - last.get(letter, -1)) * (n - index)
            last[letter] = index

        return result
