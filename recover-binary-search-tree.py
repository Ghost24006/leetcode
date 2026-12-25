# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def recoverTree(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: None Do not return anything, modify root in-place instead.
        """
        res = []
        def in_order(node) :
            if not node :
                return 
            
            in_order(node.left)
            res.append(node)
            in_order(node.right)
        
        in_order(root)

        val = sorted([node.val for node in res])
        for i in range(len(res)) :
            res[i].val = val[i]
        