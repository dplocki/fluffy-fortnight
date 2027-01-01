# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left, right = 1, n

        while left < right:
            middle = (left + right) >> 1
            if isBadVersion(middle):
                right = middle
            else:
                left = middle + 1

        return left
