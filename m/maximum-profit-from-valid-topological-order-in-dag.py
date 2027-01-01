class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        previous = [0] * n
        for u, v in edges:
            previous[v] |= 1 << u

        nodes = [(1 << v, previous[v], score[v]) for v in range(n)]
        dp = [-1] * (1 << n)
        dp[0] = 0

        for index, profit in enumerate(dp):
            if profit == -1:
                continue

            position = index.bit_count() + 1
            for bit, need, value in nodes:
                if index & bit or index & need != need:
                    continue

                new_index = index | bit
                dp[new_index] = max(dp[new_index], profit + position * value)

        return dp[-1]
