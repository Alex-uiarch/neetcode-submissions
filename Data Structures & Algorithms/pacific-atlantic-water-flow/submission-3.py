class Solution:

    def dfs(self, visited: Set[Set[int]], r: int, c: int, heights: List[List[int]], value):
        if r >= len(heights) or c >= len(heights[0]) or c < 0 or r < 0 or heights[r][c] < value or (r, c) in visited:
            return 
        visited.add((r, c))

        self.dfs(visited, r + 1, c, heights, heights[r][c])
        self.dfs(visited, r - 1, c, heights, heights[r][c])
        self.dfs(visited, r, c + 1, heights, heights[r][c])
        self.dfs(visited, r, c - 1, heights, heights[r][c])
        

    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific_visited = set()
        atlantic_visited = set()

        for i in range(len(heights[0])):
            self.dfs(pacific_visited, 0, i, heights, heights[0][i])

        for i in range(len(heights)):
            self.dfs(pacific_visited, i, 0, heights, heights[i][0])

        for i in range(len(heights[0])):
            self.dfs(atlantic_visited, len(heights) - 1, i, heights, heights[len(heights) - 1][i])
        
        for i in range(len(heights)):
            self.dfs(atlantic_visited, i, len(heights[0]) - 1, heights, heights[i][len(heights[0]) - 1])

        together = atlantic_visited & pacific_visited
        together = [list(x) for x in together]

        together = sorted(together, key=lambda x: (x[0], x[1]))
        return together