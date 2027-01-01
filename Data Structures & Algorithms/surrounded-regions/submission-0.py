class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])
        directions = [[-1,0], [1,0], [0,-1], [0,1]]
        safe = [[False for _ in range(COLS)] for _ in range(ROWS)]
        def dfs(r, c):
            safe[r][c] = True
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if (nr < 0 or nc < 0 or nr >= ROWS or nc >= COLS or board[nr][nc] == "X" or safe[nr][nc]):
                    continue
                dfs(nr, nc)

        for r in range(ROWS):
            if board[r][0] == "O":
                dfs(r,0)
            if board[r][COLS - 1] == "O":
                dfs(r, COLS - 1)
        for c in range(COLS):
            if board[0][c] == "O":
                dfs(0,c)
            if board[ROWS - 1][c] == "O":
                dfs(ROWS - 1, c)
        for r in range(ROWS):
            for c in range(COLS):
                if not safe[r][c]:
                    board[r][c] = "X"