# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def inorderTraversal(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[int]
        """
        res = []
        def dfs_in(node) :
            if node is None :
                return
            dfs_in(node.left)
            res.append(node.val)
            dfs_in(node.right)
        dfs_in(root)
        return res