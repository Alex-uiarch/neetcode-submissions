class Solution:
    def __init__(self):
        self.count = int

    def dfs(self, grid: List[List[int]], r: int, c: int):
        if r >= len(grid) or r < 0 or c >= len(grid[0]) or c < 0:
            return

        if grid[r][c] == 0:
            return 

        grid[r][c] = 0
        self.count += 1

        self.dfs(grid, r + 1, c)
        self.dfs(grid, r - 1, c)
        self.dfs(grid, r, c + 1)
        self.dfs(grid, r, c - 1)

    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        lst = []

        self.count = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    self.dfs(grid, i, j)
                    lst.append(self.count)
                    self.count = 0

        if len(lst) == 0:
            return 0

        return max(lst)





        