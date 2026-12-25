# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    
    def maxPathSum(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        maxi = [float("-inf")]
        def solve(node) :
            if not node :
                return 0
            l_sum = solve(node.left)
            if l_sum < 0 :
                l_sum = 0
            r_sum = solve(node.right)
            if r_sum < 0 :
                r_sum = 0
            maxi[0] = max(maxi[0] , node.val+l_sum+r_sum)

            return max(l_sum , r_sum) + node.val
        solve(root)
        return maxi[0]