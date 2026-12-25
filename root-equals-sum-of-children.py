# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def checkTree(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """
        self.s = 0
        def check(node) :
            if not node :
                return 0
            if not node.left and not node.right :
                self.s += node.val
                return  node.val    
            l_sum = check(node.left)
            r_sum = check(node.right)
            return l_sum + r_sum
        return check(root) == root.val