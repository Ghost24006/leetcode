class Solution(object):
    def merge(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
        # Edge Case: If the input list is empty, return an empty list immediately
        if not intervals:
            return []

        # 1. CHRONOLOGICAL SORT PATTERN
        # Crucial for merging problems: Sort by START time so intervals are processed in order.
        # Time Complexity for sorting: O(N log N)
        intervals.sort(key = lambda x : x[0])
        
        n = len(intervals)
        
        # 2. OUTPUT BUFFER SETUP
        # Initialize the result array with the first interval to establish a base case.
        merged = [intervals[0]]

        # 3. LINEAR SCAN PATTERN - O(N) Time
        # Start checking from the 2nd interval (index 1) up to the end.
        for i in range(1 , n) :
            # OVERLAP CONDITION: 
            # If the current interval starts BEFORE or EXACTLY when the last merged interval ends, they clash.
            if intervals[i][0] <= merged[-1][1] :
                # ACTION: Merge them by stretching the last merged interval's end time 
                # to the true maximum value between the two clashing boundaries.
                merged[-1][1] = max(intervals[i][1] , merged[-1][1])
            else :
                # NO OVERLAP CONDITION:
                # The current interval starts completely after the last merged interval has ended.
                # ACTION: It is a clean new range. Safely append it to our results buffer.
                merged.append(intervals[i])
                
        # 4. FINAL RETURN
        # Time Complexity: O(N log N) [dominated by sorting]
        # Space Complexity: O(N) [for storing the new 'merged' list]
        return merged