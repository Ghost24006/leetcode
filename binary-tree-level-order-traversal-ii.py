# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def levelOrderBottom(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[List[int]]
        """
        if not root :
            return []
        res = []
        q = deque([root])
        while q :
            c = []
            for _ in range(len(q)) :
                e = q.popleft()
                c.append(e.val)

                if e.left :
                    q.append(e.left)
                if e.right :
                    q.append(e.right)
            res.append(c)
        return res[::-1]