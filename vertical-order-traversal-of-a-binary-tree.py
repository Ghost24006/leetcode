from collections import deque

# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution(object):
    def verticalTraversal(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[List[int]]
        """
        res = {}
        if not root:
            return []
        
        ans = []
        q = deque([(root, 0, 0)]) 
        
        while q:
            e, row, line = q.popleft()
            
            if line not in res:
                # ✅ FIX 1: Yahan tuple () lagana zaroori tha list ke andar
                res[line] = [(row, e.val)] 
            else:
                res[line].append((row, e.val))
                
            if e.left:
                q.append((e.left, row + 1, line - 1))
            if e.right:
                q.append((e.right, row + 1, line + 1))
                
        for i in sorted(res.items()):
            val_list = i[1]
            val_list.sort()
            
            # Aapka banaya hua logic bilkul sahi hai 👍
            col_output = [val for row, val in val_list]
            
            # ✅ FIX 2: val_list ki jagah col_output ko append karenge
            ans.append(col_output) 
            
        return ans
