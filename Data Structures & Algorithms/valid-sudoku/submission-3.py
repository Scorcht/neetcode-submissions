class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row = {}
        col = {}
        box = {}
        for i in range(9):
            row[i] = set()
            col[i] = set()
            box[i] = set()
        for i in range(len(board)):
            for j in board[i]:
                if j == ".":
                    pass
                elif j in row[i]:
                    return False
                else:
                    row[i].add(j)
        for i in range(len(board[0])):
            for j in range(len(board)):
                if board[j][i] == ".":
                    pass
                elif board[j][i] in col[i]:
                    return False
                else :
                    col[i].add(board[j][i])
        for i in range(0,len(board),3):
            for j in range(0,len(board[i]),3):
                for k in range(3):
                    for l in range(3):
                        if board[i+k][j+l] == ".":
                            pass
                        elif board[i+k][j+l] in box[i + j//3]:
                            return False
                        else:
                            box[i+j//3].add(board[i+k][j+l])
        return True



