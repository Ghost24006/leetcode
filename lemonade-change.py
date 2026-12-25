class Solution(object):
    def lemonadeChange(self, bills):
        """
        :type bills: List[int]
        :rtype: bool
        """
        if bills[0] > 5 :
            return False
        five = 0
        ten = 0
        n = len(bills)
        for i in range(n) :
            if bills[i] == 5 :
                five += 1
            elif bills[i] == 10 :
                ten += 1
                if five >= 1 :
                    five -= 1
                else :
                    return False
            elif bills[i] == 20 :
                if ten > 0 and five > 0 :
                    ten -= 1
                    five -= 1
                elif five >= 3 :
                    five -= 3
                else :
                    return False
        return True