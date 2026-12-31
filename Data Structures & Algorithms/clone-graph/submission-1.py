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
                return old_to_new[curr]
            
            old_to_new[curr] = Node(curr.val)
            for n in curr.neighbors:
                old_to_new[curr].neighbors.append(dfs(n))
            return old_to_new[curr]
            
        return dfs(node) if node else None