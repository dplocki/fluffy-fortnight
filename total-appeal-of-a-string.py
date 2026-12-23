class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        result = 0
        counter = {}

        for start in range(n):
            counter = { s[start]: 1 }
            unique = 1
            result += unique

            for end in range(start + 1, n):
                value = counter.get(s[end], 0)
                if value == 0:
                    unique +=1

                counter[s[end]] = value + 1

                result += unique

        return result
