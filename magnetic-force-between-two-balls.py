class Solution(object):
    def maxDistance(self, position, m):
        """
        :type position: List[int]
        :type m: int
        :rtype: int
        """
        position.sort()
        left = 1
        right = position[-1] - position[0]
        res = left

        while left <= right :
            mid = (left + right) // 2
            ball_count =  1
            last_place = position[0]
            for i in range(1 , len(position)) :
                if position[i] - last_place >= mid :
                    ball_count += 1
                    last_place = position[i]
                
            if ball_count >= m :
                res = mid
                left = mid + 1
            else :
                right = mid - 1
            
        return res