class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        output = []
        curr = []

        def dfs(opened, closed):
            if (len(curr) == 2 * n):
                output.append("".join(curr))
                return
            if (opened < n):
                curr.append("(")
                dfs(opened + 1, closed)
                curr.pop()
            if (closed < opened):
                curr.append(")")
                dfs(opened, closed + 1)
                curr.pop()
        dfs(0, 0)
        return output