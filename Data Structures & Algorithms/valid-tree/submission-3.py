class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        connects = {i:set() for i in range(n)}
        for i, j in edges:
            connects[i].add(j)
            connects[j].add(i)

        reached = set()

        def dfs(prev, node):
            if node in reached:
                return False
            reached.add(node)
            for con in connects[node]:
                if con == prev:
                    continue
                if not dfs(node, con):
                    return False
            return True

        return dfs(None, 0) and len(reached) == n