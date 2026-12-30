class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        col = set()
        pos_diag = set()
        neg_diag = set()

        output = []
        curr = [["."] * n for i in range(n)]

        def backtrack(row):
            if row == n:
                temp = ["".join(r) for r in curr]
                output.append(temp)
                return
            
            for column in range(n):
                if column in col or (row + column) in pos_diag or (row - column) in neg_diag:
                    continue
                
                col.add(column)
                pos_diag.add(row + column)
                neg_diag.add(row - column)
                curr[row][column] = "Q"

                backtrack(row + 1)
                col.remove(column)
                pos_diag.remove(row + column)
                neg_diag.remove(row - column)
                curr[row][column] = "."

        backtrack(0)
        return output
