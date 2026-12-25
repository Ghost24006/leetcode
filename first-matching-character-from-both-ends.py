class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        # 1)
        # i = 0
        # j = len(s) - 1
        # while i <= j :
        #     if s[i] == s[j] :
        #         return i
            
        #     i += 1
        #     j -= 1
        
        # return -1
        # 2) 
        # n = len(s)
        # for i in range((n + 1) // 2) :
        #     if s[i] == s[n - i - 1] :
        #         return i
            
        # return -1
        i = 0
        for j in range(len(s) - 1 , -1 , -1) :
            if s[i] == s[j] :
                return i
            
            i += 1
        
        return -1