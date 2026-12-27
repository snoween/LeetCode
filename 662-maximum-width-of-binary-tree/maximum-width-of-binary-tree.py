# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def widthOfBinaryTree(self, root: TreeNode | None) -> int:
        """
        Solution: BFS - layer
        - For each node with root index is i
        - node.left index is: 2 * i
        - node.right index is: 2 * i + 1
        - width of each level = most right index - most left index + 1
        - update max width every level
        """
        if not root:
            return 0

        queue = deque()
        queue.append([root, 0])     # [node, index]

        max_width = 0
        while queue:
            current_width = queue[-1][1] - queue[0][1] + 1
            max_width = max(max_width, current_width)

            # update queue
            n = len(queue)
            for _ in range(n):
                node, index = queue.popleft()
                if node.left:
                    queue.append([node.left, 2 * index])
                if node.right:
                    queue.append([node.right, 2 * index + 1])
        
        return max_width