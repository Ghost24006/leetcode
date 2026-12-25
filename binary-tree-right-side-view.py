# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution(object):
    def rightSideView(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[int]
        """
        # Brute force can be the level order traversal with the help of a lvl size :
        # if not root :
        #     return []
        # ans = []
        # q = deque([root])
        # while q :
        #     lvl_size = len(q)

        #     for i in range(len(q)) :
        #         e = q.popleft()
        #         if i == lvl_size - 1 :
        #             ans.append(e.val)
        #         if e.left :
        #             q.append(e.left)
        #         if e.right :
        #             q.append(e.right)
        # return ans
        # but here the problem is that iska TC : O(n) hai but space O(n) hai we can actually minimize it to O(h)
        # by using dfs and reverse post order travaersal logic (root->right->left) bs har level me ek bat chechk krenge agr res ki len level ke equal h tbhi add kro warna nahi (cz as hume right view dikhana hai and hum pehle right ko visit kr rhe hai mtln pehle right wala hi aygea so pehle wala hi bs chahiye us level ka)

        ans = []
        def rev_post(node , level) :
            if not node :
                return 
            if len(ans) == level :
                ans.append(node.val)
            if node.right :
                rev_post(node.right , level + 1)
            if node.left :
                rev_post(node.left , level + 1)
        rev_post(root , 0)
        return ans