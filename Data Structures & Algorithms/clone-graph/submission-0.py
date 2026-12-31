"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        old_to_new = {}

        def dfs(curr): 
            if (curr in old_to_new):
                return
            
            old_to_new[curr] = Node(curr.val)
            for n in curr.neighbors:
                dfs(n)
                old_to_new[curr].neighbors.append(old_to_new[n])
            
        
        if not node:
            return None
        
        dfs(node)
        return old_to_new[node]