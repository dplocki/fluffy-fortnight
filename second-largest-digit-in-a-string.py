class Solution:
    def secondHighest(self, s: str) -> int:
        digits = sorted(filter(lambda c: c.isdigit(), set(s)), reverse=True)
        return int(digits[1]) if len(digits) > 1 else -1
