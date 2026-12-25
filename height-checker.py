class Solution:
    def heightChecker(self, heights: list[int]) -> int:
        c = 0
        arr = heights.copy()
        heights.sort()

        for i in range(len(heights)) :
            if heights[i] != arr[i] :
                c += 1
        return c