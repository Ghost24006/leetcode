# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isBalanced(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """
        def depth(node) :
            if not node :
                return 0
            l = depth(node.left)
            if l == -1 :
                return -1
            r = depth(node.right)
            if r == -1 :
                return -1
            if abs(l - r) <= 1 :
                return max(l , r)+1
            else :
                return -1
        return depth(root) != -1