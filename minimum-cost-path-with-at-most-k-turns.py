import heapq

class Solution(object):
    def minCost(self, grid, k):
        """
        :type grid: List[List[int]]
        :type k: int
        :rtype: int
        """
        m, n = len(grid), len(grid[0])
        
        # Directions: 0: Up, 1: Down, 2: Left, 3: Right
        dr = [-1, 1, 0, 0]
        dc = [0, 0, -1, 1]
        
        # dist[r][c][direction][turns] tracking matrix initialized to infinity
        # direction goes from 0 to 3. turns goes from 0 to k.
        dist = [[[[float('inf')] * (k + 1) for _ in range(4)] for _ in range(n)] for _ in range(m)]
        
        # Priority Queue stores: (cost, r, c, direction, turns)
        # We use direction = -1 at the starting cell to indicate no initial turn penalty
        pq = [(grid[0][0], 0, 0, -1, 0)]
        
        while pq:
            cost, r, c, d, turns = heapq.heappop(pq)
            
            # Since Dijkstra's greedily picks the minimum cost, 
            # the first time we pop the target cell, it is guaranteed to be optimal.
            if r == m - 1 and c == n - 1:
                return cost
                
            # If we've already found a cheaper or equal path to this specific state, skip
            if d != -1 and cost > dist[r][c][d][turns]:
                continue
                
            # Move in all 4 possible directions
            for i in range(4):
                nr, nc = r + dr[i], c + dc[i]
                
                # Check boundaries
                if 0 <= nr < m and 0 <= nc < n:
                    new_turns = turns
                    # A turn happens if we had a previous direction and it doesn't match the new one
                    if d != -1 and d != i:
                        new_turns += 1
                    
                    # Only proceed if we haven't violated the max turns limit constraint
                    if new_turns <= k:
                        next_cost = cost + grid[nr][nc]
                        
                        # Relaxation
                        if next_cost < dist[nr][nc][i][new_turns]:
                            dist[nr][nc][i][new_turns] = next_cost
                            heapq.heappush(pq, (next_cost, nr, nc, i, new_turns))
                            
        return -1
