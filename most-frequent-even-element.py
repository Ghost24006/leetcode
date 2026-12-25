class Solution(object):
    def mostFrequentEven(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        hash_map = {}
        
        # Step 1: Count frequencies of even numbers correctly
        for i in nums:
            if i % 2 == 0:
                if i not in hash_map:
                    hash_map[i] = 1  # Start at 1 for the first occurrence
                else:
                    hash_map[i] += 1
                    
        # If no even numbers were found, return -1
        if not hash_map:
            return -1
            
        max_freq = -1
        ans = -1
        
        # Step 2: Find the most frequent even element
        for num, freq in hash_map.items():
            # Condition 1: Current number has a strictly higher frequency
            # Condition 2: Frequencies are equal, but the current number is smaller (tie-breaker)
            if freq > max_freq or (freq == max_freq and num < ans):
                max_freq = freq
                ans = num
                
        return ans
