class Solution:
    def canAliceWin(self, n: int) -> bool:
        if n < 10 :
            return False
        c = -1
        n -= 10
        no_of_stone = 9
        while n >= no_of_stone and no_of_stone > 0:
            n -= no_of_stone
            c = -c
            no_of_stone -= 1
        
        return c == -1