# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def pathSum(self, root, targetSum):
        """
        :type root: Optional[TreeNode]
        :type targetSum: int
        :rtype: List[List[int]]
        """
        if not root :
            return []
        res = []
        c = []
        s = [0]
        def dfs_sum(node , targetSum) :
            if not node :
                return 
            s[0] += node.val
            c.append(node.val)
            if not node.left and not node.right :
                if s[0] == targetSum :
                    res.append(c[:])
            dfs_sum(node.left , targetSum)
            dfs_sum(node.right , targetSum)
            s[0] -= node.val
            c.pop()
        dfs_sum(root , targetSum)
        return res