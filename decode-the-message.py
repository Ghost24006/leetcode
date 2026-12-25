class Solution:
    def decodeMessage(self, key: str, message: str) -> str:
        hash_map = {" " : " "}
        j = 0

        for i in key :
            if i not in hash_map :
                hash_map[i] = chr(j + 97)
                j += 1
        
        s = ""
        for i in message :
            s += hash_map[i]
        
        return s