# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def averageOfSubtree(self, root):
        """
        :type root: TreeNode
        :rtype: int
        """
        self.ans = 0

        def find_avg  ( node ) :
            if not node :
                return 0 , 0
            l_sum , l_count = find_avg(node.left)
            r_sum , r_count = find_avg(node.right)

            tot = node.val + l_sum + r_sum
            c = 1 + l_count + r_count

            if tot // c == node.val :
                self.ans += 1
            return tot , c
        find_avg(root)

        return self.ans