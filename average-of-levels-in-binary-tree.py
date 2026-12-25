# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution(object):
    def averageOfLevels(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[float]
        """
        if not root :
            return []

        res = []
        q = deque([root])
        while q :
            s = 0
            # l = len(q)
            c = 0
            for _ in range(len(q)) :
                e = q.popleft()
                s += e.val
                c += 1
                if e.left :
                    q.append(e.left)
                if e.right :
                    q.append(e.right)
            res.append(s / float(c))
        return res