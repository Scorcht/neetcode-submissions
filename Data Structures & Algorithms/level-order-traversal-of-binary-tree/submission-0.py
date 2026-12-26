# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        
        lst = []
        order = deque([root])

        while order:
            level = []
            for i in range(len(order)):
                first = order.popleft()
                level.append(first.val)
                if (first.left):
                    order.append(first.left)
                if (first.right):
                    order.append(first.right)
            lst.append(level)
        return lst
            
