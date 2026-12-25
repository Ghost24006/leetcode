"""
# Definition for a Node.
class Node(object):
    def __init__(self, val=0, left=None, right=None, next=None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""
from collections import deque
class Solution(object):
    def connect(self, root):
        """
        :type root: Node
        :rtype: Node
        """
        if not root :
            return None
        q = deque([root])
        while q :
            l = len(q)
            for i in range(l) :
                e = q.popleft()
                if i < l-1 :
                    e.next = q[0]
                else :
                    e.next = None
                if e.left :
                    q.append(e.left)
                if e.right :
                    q.append(e.right)
        return root