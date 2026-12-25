class Solution(object):
    def passwordStrength(self, password):
        """
        :type password: str
        :rtype: int
        """
        hash_set = set(password)
        tot = 0
        for i in hash_set :
                if 97 <= ord(i) <= 122 :
                    tot += 1
                elif 65 <= ord(i) <= 90 :
                    tot += 2
                elif 48 <= ord(i) <= 57 :
                    tot += 3
                else :
                    tot += 5
        
        return tot