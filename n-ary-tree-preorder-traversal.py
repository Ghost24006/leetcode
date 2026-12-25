"""
# Definition for a Node.
class Node(object):
    def __init__(self, val=None, children=None):
        self.val = val
        self.children = children
"""

class Solution(object):
    def preorder(self, root):
        """
        :type root: Node
        :rtype: List[int]
        """
        res = []
        def dfs(node) :
            if not node :
                return
            res.append(node.val)
            if node.children :
                for i in node.children :
                    dfs(i)
        dfs(root)
        return res