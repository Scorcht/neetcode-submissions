# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        lst = []
        order = deque([root])
        while order:
            for i in range(len(order)):
                first = order.popleft()
                if (i == 0):
                    lst.append(first.val)
                if (first.right):
                    order.append(first.right)
                if (first.left):
                    order.append(first.left)
        return lst