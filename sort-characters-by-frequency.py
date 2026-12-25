class Solution(object):
    def frequencySort(self, s):
        """
        :type s: str
        :rtype: str
        """
        hash_map = {}
        for i in s :
            hash_map[i] = hash_map.get(i , 0) + 1
        
        s_hash = sorted(hash_map.items() , key = lambda i : i[1] , reverse = True)
        ans = ""
        for u , v in s_hash :
            ans += u * v
        
        return ans