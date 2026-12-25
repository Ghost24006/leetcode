# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def binaryTreePaths(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[str]
        """
        res = []
        def backtrack(node , cp) :
            if not node :
                return
            if not cp :
                cp = str(node.val)
            else :
                cp = cp + "->" + str(node.val)
            if not node.left and not node.right :
                res.append(cp)
                return
            backtrack(node.left , cp)
            backtrack(node.right , cp)
        backtrack(root , "")
        return res