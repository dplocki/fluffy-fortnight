class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        result = 0
        prev_start = 0
        start = 0

        for end in range(1, n + 1):
            if end < n and nums[end] >= nums[end - 1]:
                continue

            result = max(result, min(end - start + 1, n))

            if start > 0:
                fix_left = start - prev_start == 1 or nums[start - 2] <= nums[start]
                fix_right = end - start == 1 or nums[start - 1] <= nums[start + 1]

                if fix_left or fix_right:
                    result = max(result, end - prev_start)

            prev_start = start
            start = end

        return result
