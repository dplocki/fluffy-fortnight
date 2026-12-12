class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        tmp = list(map(abs, nums))
        tmp.sort(reverse=True)

        return tmp[0] * tmp[1] * 10**5
