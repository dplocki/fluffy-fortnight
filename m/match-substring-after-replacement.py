class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, sub_n = len(s), len(sub)

        avaible_letters = defaultdict(set)
        for p in mappings:
            avaible_letters[p[0]].add(p[1])

        for n_index in range(n - sub_n + 1):
            for sub_index in range(sub_n):
                if (s[n_index + sub_index] != sub[sub_index]
                    and s[n_index + sub_index] not in avaible_letters[sub[sub_index]]):
                    break

                if sub_index == sub_n - 1:
                    return True

        return False
