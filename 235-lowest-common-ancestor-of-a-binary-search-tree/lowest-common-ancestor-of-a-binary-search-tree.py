# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        """
        Solution: 
        """
        lower = min(p.val, q.val)
        upper = max(p.val, q.val)

        while root:
            if lower <= root.val <= upper:
                return root
            elif upper < root.val:
                root = root.left
            else:
                root = root.right
        
        return root