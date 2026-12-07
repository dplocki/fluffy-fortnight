class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        result, index = 0, 0

        while index < n:
            if hamsters[index] == 'H':
                if index + 1 < n and hamsters[index + 1] == '.':
                    result += 1
                    index += 2
                elif index - 1 >= 0 and hamsters[index - 1] == '.':
                    result += 1
                else:
                    return - 1

            index += 1

        return result
