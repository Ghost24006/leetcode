class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        # ans = str(set(word))
        # target = -1
        # if ch in ans :
        #     target = word.index(ch)
        # return word[:target + 1][::-1] + word[target + 1 : ]
        res = list(word)
        for i in range(len(res)) :
            if res[i] == ch :
                j = 0
                k = i
                while j < k :
                    res[j] , res[k] = res[k] , res[j]
                    j += 1
                    k -= 1
                break
                
        return "".join(res)