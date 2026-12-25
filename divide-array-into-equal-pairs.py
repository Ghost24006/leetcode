class Solution(object):
    def divideArray(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        hash_map = {}
        for i in nums :
            if i not in hash_map :
                hash_map[i] = 1
            else :
                hash_map[i] += 1
        
        for i in hash_map :
            if hash_map[i] % 2 != 0 :
                return False
        return True