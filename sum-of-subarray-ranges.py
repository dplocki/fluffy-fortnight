class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n, result = len(nums), 0 
        stack = []
        
        for right in range(n + 1):
            while stack and (right == n or nums[stack[-1]] >= nums[right]):
                prev = stack.pop()
                left = -1 if not stack else stack[-1]
                result -= nums[prev] * (prev - left) * (right - prev)

            stack.append(right)

        stack = []

        for right in range(n + 1):
            while stack and (right == n or nums[stack[-1]] <= nums[right]):
                prev = stack.pop()
                left = -1 if not stack else stack[-1]
                result += nums[prev] * (prev - left) * (right - prev)

            stack.append(right)
        
        return result
