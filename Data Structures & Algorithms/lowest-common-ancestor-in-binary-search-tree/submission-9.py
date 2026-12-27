# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        self.best = root
        def dfs(node):
            if not node:
                return
            if (p.val <= node.val <= q.val):
                self.best = node
                return
            elif(q.val <= node.val <= p.val):
                self.best = node
                return
            elif p.val > node.val and q.val > node.val:
                dfs(node.right)
                return
            elif p.val < node.val and q.val < node.val:
                dfs(node.left)
                return
            else:
                return
        dfs(root)
        return self.best

