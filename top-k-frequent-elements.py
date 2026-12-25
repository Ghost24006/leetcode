class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        hash_map = {}
        for i in nums :
            hash_map[i] = hash_map.get(i , 0) + 1
        
        srt_list = sorted(hash_map.items() , key = lambda x : x[1] , reverse = True)

        res = [x[0] for x in srt_list[:k]]


        return res