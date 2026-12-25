class Solution(object):
    def buyChoco(self, prices, money):
        
        min1 = float('inf')
        min2 = float('inf')
        
        for p in prices:
            if p < min1:
                min2 = min1  
                min1 = p     
            elif p < min2:
                min2 = p     
                
        bill = min1 + min2
        return money - bill if bill <= money else money
