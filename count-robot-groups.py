import heapq

class Solution(object):
    def countGroups(self, position, speed, distance):
        """
        :type position: List[int]
        :type speed: List[int]
        :type distance: int
        :rtype: int
        """
        n = len(position)
        if n == 0:
            return 0
        
        # Track active neighbors using a doubly linked list structure
        left_neighbor = [i - 1 for i in range(n)]
        right_neighbor = [i + 1 for i in range(n)]
        
        # To keep track of which robots are still active independent groups
        active = [True] * n
        
        # Helper function to calculate the absolute merge time between two active groups
        def get_merge_time(i, j, current_time):
            # Calculate positions at the current simulation time
            p_i = position[i] + speed[i] * current_time
            p_j = position[j] + speed[j] * current_time
            
            # If they are already within the merge distance
            if p_j - p_i <= distance:
                return current_time
            
            # If the trailing robot is faster, calculate when they reach 'distance'
            if speed[i] > speed[j]:
                return current_time + (p_j - p_i - distance) / float(speed[i] - speed[j])
            
            return float('inf')

        # Min-heap to store events as tuples: (merge_time, left_robot_idx, right_robot_idx)
        heap = []
        
        # Initialize heap with all initial adjacent pairs
        for i in range(n - 1):
            t = get_merge_time(i, i + 1, 0.0)
            if t != float('inf'):
                heapq.heappush(heap, (t, i, i + 1))
                
        merges_count = 0
        
        while heap:
            t, i, j = heapq.heappop(heap)
            
            # Skip if either robot group has already been merged into another group
            if not active[i] or not active[j]:
                continue
                
            # Robot i merges into group j (takes j's position and speed)
            active[i] = False
            merges_count += 1
            
            # Update the doubly linked neighbors
            h = left_neighbor[i]
            right_neighbor[i] = -1
            left_neighbor[i] = -1
            
            if h != -1:
                right_neighbor[h] = j
                left_neighbor[j] = h
                
                # Calculate the new merge time between group h and group j
                t_next = get_merge_time(h, j, t)
                if t_next != float('inf'):
                    heapq.heappush(heap, (t_next, h, j))
                    
        return n - merges_count
