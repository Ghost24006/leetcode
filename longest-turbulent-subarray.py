class Solution:
    def maxTurbulenceSize(self, arr: list[int]) -> int:
        n = len(arr)
        if n < 2: return n
        
        max_len = 1  
        cur_size = 1 

        for i in range(1, n):
            #Check karo ki kya pichle 3 elements alternate (ZigZag) wave bana rahe hain
            if i >= 2 and ((arr[i - 2] < arr[i - 1] > arr[i]) or (arr[i - 2] > arr[i - 1] < arr[i])):
                cur_size += 1 # ZigZag sahi chal raha hai, size badhao
            
            # Agar dono elements barabar hain, toh wave flat ho gayi
            elif arr[i] == arr[i - 1]:
                cur_size = 1 
                
            # Wave alternate nahi ki par equal bhi nahi hai (Naya valid pair mila)
            else:
                cur_size = 2  # Purani tooti, par yahan se 2 size ki nayi wave shuru
            
            max_len = max(max_len, cur_size)
        
        return max_len
