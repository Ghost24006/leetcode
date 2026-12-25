# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def largestValues(self, root: TreeNode | None) -> list[int]:
        if not root :
            return []
        
        res = []
        q = [root]

        while q :
            new_ele = []
            maxi = float("-inf")

            for node in q :
                if node.val > maxi :
                    maxi = node.val
                
                if node.left :
                    new_ele.append(node.left)
                if node.right :
                    new_ele.append(node.right)
            res.append(maxi)

            q = new_ele
        
        return res