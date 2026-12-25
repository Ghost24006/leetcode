class Solution(object):
    def areNumbersAscending(self, s):
        """
        :type s: str
        :rtype: bool
        """
        lst_sm = float("-inf")
        found = True
        for i in s.split() :
            if i.isdigit() :
                if int(i) > lst_sm :
                    lst_sm = int(i)
                else :
                    found = False
                    break
        
        return found