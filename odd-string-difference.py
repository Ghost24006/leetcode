class Solution:
    def oddString(self, words: list[str]) -> str:
        diff_map = {}
        
        for word in words:
            
            diff = []
            for i in range(1, len(word)):
                diff.append(ord(word[i]) - ord(word[i-1]))
            diff_tuple = tuple(diff) 
            
            if diff_tuple in diff_map:
                diff_map[diff_tuple][1] += 1 
            else:
                diff_map[diff_tuple] = [word, 1]                 
        for diff_tuple, (word, count) in diff_map.items():
            if count == 1:
                return word
