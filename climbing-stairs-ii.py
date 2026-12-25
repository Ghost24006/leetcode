class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        # res = [float("inf")] * (n+1)

        # res[0] = 0

        # for i in range(1 , n+1) :

        #     for j in [1 , 2 , 3] :
        #         jump = i - j
        #         if jump >= 0 :
        #             cost = res[jump] + costs[i - 1] + (j) ** 2
        #             res[i] = min(res[i] , cost)
            

        # return res[n]

        f0 , f1 , f2 = 0 , 0 , 0
        for i in costs :
            f0 , f1 , f2 = f1 , f2 , min(f0 + 9 , f1 + 4 , f2 + 1) + i
        
        return f2