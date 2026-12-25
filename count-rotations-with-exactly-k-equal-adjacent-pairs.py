class Solution(object):
    def countRotations(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        n = len(s)
        if n == 0:
            return 1 if k == 0 else 0
            
        # Step 1: Compute total adjacent matches in a circular manner
        total_circular_matches = 0
        for i in range(n):
            if s[i] == s[(i + 1) % n]:
                total_circular_matches += 1
                
        valid_rotations_count = 0
        
        # Step 2: Evaluate the linear score for each cyclic shift from 0 to n-1
        for shift in range(n):
            # The pair that gets split across the boundary for a given shift
            # is between index (shift - 1) % n and shift
            split_index = (shift - 1) % n
            
            # If the split pair was a match, it doesn't contribute to the linear score
            if s[split_index] == s[shift]:
                current_score = total_circular_matches - 1
            else:
                current_score = total_circular_matches
                
            if current_score == k:
                valid_rotations_count += 1
                
        return valid_rotations_count