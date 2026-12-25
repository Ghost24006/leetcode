class Solution:
    def categorizeBox(self, length: int, width: int, height: int, mass: int) -> str:
        bulky = False
        vol = length * width * height
        if length >= 10000 or width >= 10000 or height >= 10000 or vol >= 1000000000 :
            bulky = True
        if mass >= 100 :
            if bulky :
                return "Both"
            else :
                return "Heavy"
        
        else :
            if bulky :
                return "Bulky"
            else :
                return "Neither"