class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        ans = [i for i , _ in sorted(zip(names , heights) , key = lambda x : x[1] , reverse = True)]
        return ans