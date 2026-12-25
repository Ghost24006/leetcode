class Solution(object):
    def myAtoi(self, s):
        """
        :type s: str
        :rtype: int
        """
        sign = 1
        maxi = 2 ** 31 - 1
        mini = -2 ** 31
        hash_map =  {"1" : 1 , "2" : 2 , "3" : 3 , "4" : 4 , "5" : 5 , "6" : 6 , "7" : 7 , "8" : 8 , "9" : 9 , "0" : 0}
        n = len(s)
        res = 0
        i = 0
        while i < n and s[i] == " " :
            i += 1
        st = i
        for j in range(st , n) :
            if 48 <= ord(s[j]) <= 57 :
                res = res * 10 + hash_map[s[j]]
            elif s[j] == "-" and j == st :
                sign = -1
            elif s[j] == "+" and j == st :
                sign = 1
            else :
                break
        
        result = res * sign
        if result > maxi :
            return maxi
        elif result < mini :
            return mini
        else :
            return result