class Solution:
    def finalPositionOfSnake(self, n: int, commands: List[str]) -> int:
        j = 0
        for i in commands :
            if i == "RIGHT" :
                j += 1
            elif i == "LEFT" :
                j -= 1
            elif i == "UP" :
                j -= n
            else :
                j += n
            
        return j