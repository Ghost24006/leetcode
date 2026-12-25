class Solution:
    def bulbSwitch(self, n: int) -> int:
        # if n == 0 or n == 1 :
        #     return n
        # # initial = [False] * n
        # initial = [True] * n 
        # for i in range(2 , n + 1 ) :
        #     for j in range(i , n + 1 , i) :
        #         initial[j - 1] = not initial[j - 1]
            
        # return sum(initial)
        return int(math.sqrt(n))