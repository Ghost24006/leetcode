# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def flatten(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: None Do not return anything, modify root in-place instead.
        """
        curr = root

        while curr:
            # Agar left child hai, toh hi kaam karna hai
            if curr.left:
                # Left subtree ka rightmost (sabse aakhiri) node dhoondo
                prev = curr.left
                while prev.right:
                    prev = prev.right

                # Connections ko rearrange karo
                prev.right = curr.right  # Current ka right ab prev ke right me jud gaya
                curr.right = curr.left  # Left wala pura tree ab Right ban gaya
                curr.left = None  # Left ko khali (None) kar diya

            #  Pointers shift karne ke baad agle node par chalo
            curr = curr.right
