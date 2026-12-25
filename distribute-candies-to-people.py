class Solution(object):
    def distributeCandies(self, candies, num_people):
        """
        :type candies: int
        :type num_people: int
        :rtype: List[int]
        """
        res = [0] * num_people
        i = 0
        g = 1
        while candies > 0 :
            act = min(g , candies)

            res[i % num_people] += act

            candies -= act
            g += 1
            i += 1
        
        return res