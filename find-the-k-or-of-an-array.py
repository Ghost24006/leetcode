class Solution:
    def findKOr(self, nums: List[int], k: int) -> int:
        res = [0] * 31
        
        for i in nums:
            s = bin(i)[2:]
            
            for i in range(len(s)):
                char = s[len(s) - 1 - i]
                if char == '1':
                    res[i] += 1
                
        st = ""
        for i in range(30, -1, -1):
            if res[i] >= k:
                st += "1"
            else:
                st += "0"
                
        return int(st, 2)
