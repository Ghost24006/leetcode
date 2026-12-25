# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution(object):

    def levelOrder(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[List[int]]
        """
        if not root:
            return []

        res = []
        q = deque([root])  # Initialize queue with root

        while q:  # 1. FIXED: Run while queue is NOT empty
            level_size = len(q)  # 2. FIXED: Snapshot size of current row
            current_level = []

            # Process all nodes belonging to the current level
            for _ in range(level_size):
                node = q.popleft()
                current_level.append(node.val)

                # Push children to queue for the next level
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)

            res.append(current_level)  # Add the full row to results

        return res
