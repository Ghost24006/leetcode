# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def sumRootToLeaf(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        def dfs(node,current_value) :
            if not node : 
                return 0
            current_value = (current_value << 1) | node.val


            if not node.left and not node.right :
                return current_value
            return dfs(node.left,current_value) + dfs(node.right,current_value)
        return dfs(root,0)