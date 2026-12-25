# class Solution:
#     def findPermutationDifference(self, s: str, t: str) -> int:
#         if len(s) != len(t) :
#             return 0
#         char_set = {char : i for i , char in enumerate(s)}
#         hash_map = {}

#         tot = 0
#         for i , ch in enumerate(t) :
#             tot += abs(char_set[ch] - i)
        
#         return tot
class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        return sum(abs(i - t.index(char)) for i, char in enumerate(s))
