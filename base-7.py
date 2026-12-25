class Solution(object):
    def convertToBase7(self, num):
        """
        :type num: int
        :rtype: str
        """
        def base_7 (num) :
            s = ""
            while num != 0 :
                s += str(num % 7)
                num //= 7 
            
            return s[::-1]
            
        is_negative = False

        if num == 0 :
            return "0"
        
        if num < 0 :
            is_negative = True
        
        res = base_7(abs(num))
        if is_negative :
            return "-" + str(res)
        return str(res)