class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        result = 0
        
        for start in range(n - 1):
            mininum = nums[start]
            maximum = nums[start]

            for i in range(start, n):
                mininum = min(mininum, nums[i])
                maximum = max(maximum, nums[i])

                result += maximum - mininum

        return result
