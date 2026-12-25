class Solution:
    def reformatDate(self, date: str) -> str:
        res = date.split()[::-1]
        
        if res[1] == "Jan": mn = "01"
        elif res[1] == "Feb": mn = "02"
        elif res[1] == "Mar": mn = "03"
        elif res[1] == "Apr": mn = "04"
        elif res[1] == "May": mn = "05"
        elif res[1] == "Jun": mn = "06"
        elif res[1] == "Jul": mn = "07"
        elif res[1] == "Aug": mn = "08"
        elif res[1] == "Sep": mn = "09"
        elif res[1] == "Oct": mn = "10"
        elif res[1] == "Nov": mn = "11"
        else: mn = "12"
            
        
        day = res[2][:-2]
        
        
        if len(day) == 1:
            day = "0" + day
            
        return f"{res[0]}-{mn}-{day}"
