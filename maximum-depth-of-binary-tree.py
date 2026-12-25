# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def maxDepth(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        def dfs(node) :
            if node is None :
                return 0
            l_max = dfs(node.left)
            r_max = dfs(node.right)
            return max(l_max , r_max)+1
        return dfs(root)