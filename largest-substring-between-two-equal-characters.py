class Solution(object):
    def maxLengthBetweenEqualCharacters(self, s):
        """
        :type s: str
        :rtype: int
        """
        max_len = -1
        hash_map = {}   # Yeh sirf pehla index yaad rakhega
        
        for i in range(len(s)):
            char = s[i]
            if char in hash_map:
                # Agar pehle dekh chuke hain, to absolute first index se gap nikalo
                current_len = i - hash_map[char] - 1
                # Agar ye gap purane max_len se bada hai, to update karo
                if current_len > max_len:
                    max_len = current_len
            else:
                # Agar pehli baar dikha hai, to ISKA index store karo (ise overwrite nahi karna hai)
                hash_map[char] = i
                
        return max_len
