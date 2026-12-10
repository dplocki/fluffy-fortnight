class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        number_indexes = { n: i for i, n in enumerate(nums) }

        for a, b in operations:
            index = number_indexes[a]
            nums[index] = b
            number_indexes[b] = index

        return nums
