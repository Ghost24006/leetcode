class Solution(object):
    def digitCount(self, num):
        """
        :type num: str
        :rtype: bool
        """
        hash_map = {}
        found = True
        for i in num :
            hash_map[i] = hash_map.get( i , 0) + 1
        
        for i in range(len(num)) :
            if hash_map.get(str(i) , 0) != int(num[i]) :
                found = False
                break
            
        return found