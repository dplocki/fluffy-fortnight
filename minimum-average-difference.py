class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        prefix_sum_table = list(accumulate(nums))

        return min(
            (
                abs(left_sum // (index + 1) - (0 if index == n - 1 else (prefix_sum_table[-1] - left_sum) // (n - 1 - index))),
                index
            )
            for index, left_sum in enumerate(prefix_sum_table)
        )[1]
