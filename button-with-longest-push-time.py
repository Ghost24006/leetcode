class Solution:
    def buttonWithLongestTime(self, events: List[List[int]]) -> int:
        best_button = events[0][0]       
        longest_press = events[0][1]   

        for i in range(1, len(events)):
            current_button = events[i][0]
            push_time = events[i][1] - events[i-1][1]
            
            if push_time > longest_press:
                longest_press = push_time
                best_button = current_button
                
            elif push_time == longest_press:
                best_button = min(best_button, current_button)
                
        return best_button
