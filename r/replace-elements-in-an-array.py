class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        number_indexes = { n: i for i, n in enumerate(nums) }

        for a, b in operations:
            number_indexes[b] = number_indexes[a]
            nums[number_indexes[b]] = b

        return nums
