class Solution(object):
    def numJewelsInStones(self, jewels, stones):
        """
        :type jewels: str
        :type stones: str
        :rtype: int
        """
        c = 0
        hash_set = set(jewels)

        for i in stones :
            if i in hash_set :
                c += 1

        return c