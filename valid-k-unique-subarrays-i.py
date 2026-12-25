import math

class Solution(object):
    def validSubarrays(self, nums, k, queries):
        """
        :type nums: List[int]
        :type k: int
        :type queries: List[List[int]]
        :rtype: List[bool]
        """
        n = len(nums)
        q = len(queries)
        if n == 0 or q == 0:
            return []
            
        block_size = int(max(1, n / math.sqrt(q)))
        
        # Foolproof helper function to completely avoid nested bracket syntax bugs
        def mo_sort_key(item):
            q_idx, query_range = item
            l, r = query_range
            block = l // block_size
            if block % 2 == 0:
                return (block, r)
            return (block, -r)
            
        sorted_queries = sorted(enumerate(queries), key=mo_sort_key)
        
        ans = [False] * q
        freq = {}
        
        state = {
            'distinct_count': 0,
            'odd_count': 0
        }
        
        def add(val):
            current_f = freq.get(val, 0)
            if current_f == 0:
                state['distinct_count'] += 1
                
            if current_f % 2 == 1:
                state['odd_count'] -= 1
            else:
                state['odd_count'] += 1
                
            freq[val] = current_f + 1

        def remove(val):
            current_f = freq.get(val, 0)
            if current_f == 0:
                return
            
            if current_f % 2 == 1:
                state['odd_count'] -= 1
            else:
                state['odd_count'] += 1
                
            if current_f == 1:
                state['distinct_count'] -= 1
                del freq[val]
            else:
                freq[val] = current_f - 1

        curr_l, curr_r = 0, -1
        
        for q_idx, (l, r) in sorted_queries:
            # 1. EXPAND WINDOW FIRST
            while curr_l > l:
                curr_l -= 1
                add(nums[curr_l])
            while curr_r < r:
                curr_r += 1
                add(nums[curr_r])
                
            # 2. SHRINK WINDOW SECOND
            while curr_l < l:
                remove(nums[curr_l])
                curr_l += 1
            while curr_r > r:
                remove(nums[curr_r])
                curr_r -= 1
                
            ans[q_idx] = (state['distinct_count'] == k) and (state['odd_count'] == 0)
            
        return ans