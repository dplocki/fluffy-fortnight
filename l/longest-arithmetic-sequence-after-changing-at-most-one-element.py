class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        left = [1] * n
        right = [1] * n

        for index in range(1, n):
            if index >= 2 and nums[index] - nums[index - 1] == nums[index - 1] - nums[index - 2]:
                left[index] = left[index - 1] + 1
            else:
                left[index] = 2

        for index in range(n - 2, -1, -1):
            if index + 2 < n and nums[index + 1] - nums[index] == nums[index + 2] - nums[index + 1]:
                right[index] = right[index + 1] + 1
            else:
                right[index] = 2

        result = 1

        for index in range(n):
            if index > 0:
                result = max(result, left[index - 1] + 1)
            if index < n - 1:
                result = max(result, right[index + 1] + 1)

            if 0 < index < n - 1:
                gap = nums[index + 1] - nums[index - 1]
                if gap % 2 != 0:
                    continue
                d = gap // 2

                l = 1
                if index >= 2 and nums[index - 1] - nums[index - 2] == d:
                    l = left[index - 1]

                r = 1
                if index + 2 < n and nums[index + 2] - nums[index + 1] == d:
                    r = right[index + 1]

                result = max(result, l + 1 + r)

        return result
