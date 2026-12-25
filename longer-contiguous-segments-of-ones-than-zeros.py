class Solution:
    def checkZeroOnes(self, s: str) -> bool:
        max_1 = max_0 = 0
        curr_1 = curr_0 = 0
        
        for char in s:
            if char == "1":
                curr_1 += 1
                curr_0 = 0
                max_1 = max(max_1, curr_1)
            else:
                curr_0 += 1
                curr_1 = 0
                max_0 = max(max_0, curr_0)
                
        return max_1 > max_0
