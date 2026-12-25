# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution(object):
    def invertTree(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: Optional[TreeNode]
        """
        # Brute force can be the way in which i can use the two pass method and in one pass i'll collect the node values and reverse them level wise and then create a tree with the reversed node values but this is not the right way
        if not root :
            return None
        q = deque([root])
        while q :
            for _ in range(len(q)) :
                e = q.popleft()
                if e.left or e.right :
                    e.left , e.right = e.right , e.left
                if e.left :
                    q.append(e.left)
                if e.right :
                    q.append(e.right)
        return root