class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        def dfs(row, col, i):
            if i == len(word):
                return True

            if (
                row >= len(board)
                or row < 0
                or col >= len(board[0])
                or col < 0
                or board[row][col] != word[i]
                or board[row][col] == "#"
            ):
                return False

            board[row][col] = "#"
            output = (
                dfs(row + 1, col, i + 1)
                or dfs(row, col + 1, i + 1)
                or dfs(row - 1, col, i + 1)
                or dfs(row, col - 1, i + 1)
            )
            board[row][col] = word[i]
            return output

        for row in range(len(board)):
            for col in range(len(board[0])):
                if dfs(row, col, 0):
                    return True
        return False
