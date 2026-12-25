# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution(object):
    def zigzagLevelOrder(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[List[int]]
        """
        if not root :
            return []
        res = []   
        q = deque([root])
        l_to_r = True

        while q :
            c = deque()
            for _ in range(len(q)) :
                e = q.popleft()
                if l_to_r :
                    c.append(e.val)
                else :
                    c.appendleft(e.val)
                if e.left :
                    q.append(e.left)
                if e.right :
                    q.append(e.right)
            res.append(list(c))
            l_to_r = not l_to_r
        return res