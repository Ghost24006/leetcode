class Solution:
    def compressedString(self, word: str) -> str:
        if not word :
            return ""
        
        comp = []
        n = len(word)
        i = 0 

        while i < n :
            c_char = word[i]
            c = 0

            while i < n and word[i] == c_char and c < 9 :
                c += 1
                i += 1
            
            comp.append(str(c) + c_char)
        
        return "".join(comp)