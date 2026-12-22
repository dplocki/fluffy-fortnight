class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counter = Counter(s)
        letters_in_s = len(counter)
        if letters_in_s <= k:
            return 0

        return sum(list(sorted(Counter(s).values(), reverse=True))[-letters_in_s + k:])
