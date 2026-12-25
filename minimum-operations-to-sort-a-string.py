class Solution(object):
    def minOperations(self, s):
        """
        :type s: str
        :rtype: int
        """
        #Case 0: Pehle se sorted hai
        if list(s) == sorted(s) :
            return 0
        # Case -1: Length 2 hai aur sorted nahi hai
        if len(s) == 2 :
            return -1
        mini = min(s)
        maxi  = max(s)
        
        # Case 1: Min start par hai ya Max end par hai
        if s[0] == mini or s[-1] == maxi :
            return 1
        
        # Case 2: Min ya Max me se koi bhi beech ke hisse me kahi mojud hai
    # s[1:-1] ka matlab shuruat aur aakhri index ko chhodkar beech ki string
        if mini in s[1:-1] or maxi in s[1:-1] :
            return 2
        #agr inme se kuch bi nahi hai then atleast 3 tries to lagenge to sort them 
        return 3