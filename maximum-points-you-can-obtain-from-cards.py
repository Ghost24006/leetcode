class Solution(object):
    def maxScore(self, cardPoints, k):
        """
        :type cardPoints: List[int]
        :type k: int
        :rtype: int
        """
        n = len(cardPoints)
        if n == k :
            return sum(cardPoints)
        l_sum = sum(cardPoints[:k])
        maxi = l_sum
        r_sum = 0
        r_ind = n-1

        for i in range(k-1 , -1 , -1) :
            l_sum -= cardPoints[i]
            r_sum += cardPoints[r_ind]
            r_ind -= 1
            maxi = max(maxi , l_sum+r_sum)
        return maxi