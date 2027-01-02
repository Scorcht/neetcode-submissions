class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        connects = defaultdict(list)
        for i, j in edges:
            connects[i].append(j)
            connects[j].append(i)
        output = 0
        used = set()
        def dfs(prev, node):
            if node in used:
                return
            
            used.add(node)
            for con in connects[node]:
                if con == prev:
                    continue
                dfs(node, con)
        
        for node in range(n):
            if node not in used:
                dfs(None, node)
                output += 1
        return output
