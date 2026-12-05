class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # grid = [[0]*n for _ in range(m)]
        # grid[0][0] = 1
        prev = [1]*n
        row = [0]*(n)
        row[0] = 1
        for i in range(1, m):
            for j in range(1, n):
                # if i == 0 or j == 0:
                #     grid[i][j] = 1
                # else:
                #     grid[i][j] = grid[i-1][j] + grid[i][j-1]
                row[j] = prev[j] + row[j-1]
            prev = row
            row = [0]*n
            row[0] = 1
        return prev[-1]
