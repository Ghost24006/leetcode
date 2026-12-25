class Solution(object):
    def asteroidCollision(self, asteroids):
        """
        :type asteroids: List[int]
        :rtype: List[int]
        """
        n = len(asteroids)
        stk = []
        for i in range(n) :
            if asteroids[i] > 0 :
                stk.append(asteroids[i])
            else :
                while stk and stk[-1] > 0 and stk[-1] < abs(asteroids[i]) :
                    stk.pop()
                if stk and stk[-1] == abs(asteroids[i]) :
                    stk.pop()
                elif not stk or stk[-1] < 0 :
                    stk.append(asteroids[i])
        return stk