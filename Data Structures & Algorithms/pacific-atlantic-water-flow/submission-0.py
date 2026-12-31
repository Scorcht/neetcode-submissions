class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        directions = [[-1,0], [1,0], [0,-1], [0,1]]
        pac, atl = set(), set()

        def dfs(r, c, currSet):
            currSet.add((r, c))

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if nr < 0 or nc < 0 or nr >= ROWS or nc >= COLS or heights[nr][nc] < heights[r][c] or (nr, nc) in currSet:
                    continue
                dfs(nr, nc, currSet)
        
        for c in range(COLS):
            dfs(0, c, pac)
            dfs(ROWS - 1, c, atl)
        for r in range(ROWS):
            dfs(r, 0, pac)
            dfs(r, COLS - 1, atl)
        return [[r,c] for r,c in pac & atl]
