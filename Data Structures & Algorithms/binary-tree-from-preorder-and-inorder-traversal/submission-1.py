# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        indicies = {val: index for index, val in enumerate(inorder)}
        self.pre_index = 0
        def dfs(left, right):
            if left > right:
                return None
            root_val = preorder[self.pre_index]
            self.pre_index += 1
            root = TreeNode(root_val)
            inorder_root = indicies[root_val]
            root.left = dfs(left, inorder_root - 1)
            root.right = dfs(inorder_root + 1, right)
            return root
        
        return dfs(0, len(inorder) - 1)
