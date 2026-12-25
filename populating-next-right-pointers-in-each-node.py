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
        # Agar tree khali (empty) hai, to seedhe None return kar do
        if not root:
            return None
        
        # BFS ke liye queue banayi aur usme root node daal diya
        q = deque([root])
        
        while q:
            # 1. Phele hi lock kar lo ki is level par kitne nodes hain
            l = len(q)
            
            # Is loop ke andar hum sirf current level ke nodes ko process karenge
            for i in range(l):
                # Queue ke samne se node ko nikaala (pop kiya)
                e = q.popleft()
                
                # 2. Agar ye node apne level ka aakhri node NAHI hai (i < l - 1)
                if i < l - 1:
                    # To iska agla neighbor queue ke bilkul aage (q[0]) baitha hai
                    e.next = q[0]
                else:
                    # Agar ye aakhri node hai, to iske right me koi nahi hai -> None
                    e.next = None
                
                # 3. Agle level ke bache (left aur right) queue ke piche append kar do
                if e.left:
                    q.append(e.left)
                if e.right:
                    q.append(e.right)
                    
        # Modifying done! Ab bas wahi root node wapas return kar do
        return root
