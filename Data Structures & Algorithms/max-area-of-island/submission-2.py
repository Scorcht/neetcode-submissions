class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        self.best = 0
        self.count = 0
        ROWS = len(grid)
        COLS = len(grid[0])
        directions = [[-1, 0], [1, 0], [0, -1], [0, 1]]
        def dfs(r, c):
            if (r >= ROWS or c >= COLS or r < 0 or c < 0 or grid[r][c] == 0):
                return
            
            grid[r][c] = 0
            self.count += 1
            if (self.count > self.best):
                self.best = self.count
            for dr, dc in directions:
                dfs(r + dr, c + dc)
        for r in range(ROWS):
            for c in range(COLS):
                if (grid[r][c] == 1):
                    self.count = 0
                    dfs(r, c)
        return self.best