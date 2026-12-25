# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def minDepth(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        def dfs(node) :
            if node is None :
                return 0
            l_min = dfs(node.left)
            r_min = dfs(node.right)
            if node.left is None :
                return r_min + 1
            if node.right is None :
                return l_min + 1
            return min(l_min , r_min)+1
        return dfs(root)