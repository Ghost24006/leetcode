class Solution:
    def countGoodRectangles(self, rectangles: List[List[int]]) -> int:
        max_len = 0
        c = 0
        for i in rectangles :
            mini = min(i)
            if mini > max_len :
                max_len = mini
                c = 1
            elif mini == max_len :
                c += 1
        
        return c