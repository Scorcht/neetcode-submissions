class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        connects = {i:set() for i in range(n)}
        for i, j in edges:
            connects[i].add(j)
            connects[j].add(i)

        reached = set()
        full = set()
        def dfs(prev, node):
            if node in reached:
                return False
            full.add(node)
            reached.add(node)
            for con in connects[node]:
                if con == prev:
                    continue
                if not dfs(node, con):
                    return False
            reached.remove(node)
            return True

        return dfs(None, 0) and len(full) == n