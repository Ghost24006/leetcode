# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def longestZigZag(self, root: TreeNode | None) -> int:
        
        if not root :
            return 0
        self.maxi = 0
        def dfs(node , go_left , cur_len) :
            if not node :
                return 
            self.maxi = max(self.maxi , cur_len)

            # age abhi left jana hai pichli baar ri8 gaye the to + 1 aur agr pichli baar bi left hi gye the to reset kro 1 ko
            dfs(node.left , False , cur_len + 1 if go_left else 1)
            # agr abhi right jana hai pichli baar left gye the to + 1aur agr pichli baar bi ri8 hi gye the to reset to 1
            dfs(node.right , True , cur_len + 1 if not go_left else 1)
        
        dfs(root.left , False , 1)
        dfs(root.right , True , 1)
        
        return self.maxi