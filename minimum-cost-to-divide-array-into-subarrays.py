class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        cost_for_num = list(accumulate(cost, initial=0))
        prefix_sum = list(accumulate(nums, initial=0))

        dp = { 0: 0 }
        for index in range(1, n + 1):
            dp[index] = min((
                dp[sub_index]
                 + prefix_sum[index] * (cost_for_num[index] - cost_for_num[sub_index])
                 + k * (cost_for_num[n] - cost_for_num[sub_index]))
                for sub_index in range(index)
            )

        return dp[n]
