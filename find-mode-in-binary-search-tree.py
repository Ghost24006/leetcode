# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def findMode(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[int]
        """
        hash_map = {}
        def dfs(node) :
            if not node :
                return 
            hash_map[node.val] = hash_map.get(node.val , 0) + 1

            left = dfs(node.left)
            right = dfs(node.right)
        
        dfs(root)
        maxi = float("-inf")
        for i in hash_map.values() :
            if i > maxi :
                maxi = i

        ans = []
        for u , v in hash_map.items() :
            if v == maxi :
                ans.append(u)
        
        return ans