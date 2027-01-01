class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        rows, columns = len(grid), len(grid[0])
        dp = defaultdict(int)
        result = 0

        for row_index in range(rows - 1, -1, -1):
            for column_index in range(columns):
                if grid[row_index][column_index] == 0:
                    dp[row_index, column_index] = -1
                elif column_index == 0 or row_index == rows - 1 or column_index == columns - 1:
                    dp[row_index, column_index] = 0
                else:
                    dp[row_index, column_index] = min(
                        dp[row_index + 1, column_index - 1],
                        dp[row_index + 1, column_index],
                        dp[row_index + 1, column_index + 1],
                    ) + 1

                    result += dp[row_index, column_index]

        for row_index in range(rows):
            for column_index in range(columns):
                if grid[row_index][column_index] == 0:
                    dp[row_index, column_index] = -1
                elif column_index == 0 or row_index == 0 or column_index == columns - 1:
                    dp[row_index, column_index] = 0
                else:
                    dp[row_index, column_index] = min(
                        dp[row_index - 1, column_index - 1],
                        dp[row_index - 1, column_index],
                        dp[row_index - 1, column_index + 1],
                    ) + 1

                    result += dp[row_index, column_index]

        return result
