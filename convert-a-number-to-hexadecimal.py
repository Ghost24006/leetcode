class Solution(object):
    def toHex(self, num):
        """
        :type num: int
        :rtype: str
        """
        hash_map = {0 : '0' , 1 : '1' , 2 : '2' , 3 : '3' , 4 : '4' , 5 : '5' , 6 : '6' , 7 : '7' , 8 : '8'
        , 9 : '9' , 10 : 'a' , 11 : 'b' , 12 : 'c' , 13 : 'd' , 14 : 'e' , 15 : 'f'}
        def find(num) :
            s = ""
            while num != 0 :
                s += hash_map[num % 16]
                num //= 16
            return s[::-1]
        if num == 0 :
            return "0"
        if num < 0 :
            num = num + 2 ** 32
            res = find(num)
        else :
            res = find(num)
        
        return res