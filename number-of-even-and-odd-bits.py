class Solution(object):
    def evenOddBit(self, n):
        """
        :type n: int
        :rtype: List[int]
        """
        # even = odd = 0
        # s = str(bin(n)[2:])[::-1]
        # for i in range(len(s)) :
        #     if i % 2 == 0 and s[i] == "1" :
        #         even += 1
        #     elif i % 2 != 0 and s[i] == "1" :
        #         odd += 1
            
        # return [even , odd]
        even = odd = 0
        i = 0
        
        while n > 0:
            # Check if the rightmost bit is 1
            if n & 1: 
                if i % 2 == 0:
                    even += 1
                else:
                    odd += 1
            
            n >>= 1  # Shift right by 1 to look at the next bit
            i += 1   # Move to the next bit index
            
        return [even, odd]