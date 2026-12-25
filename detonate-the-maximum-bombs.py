class Solution:
    def maximumDetonation(self, bombs: list[list[int]]) -> int:
        if not bombs :
            return 0
        
        n = len(bombs)
        hash_map = {}
        for i in range(n) :
            hash_map[i] = []
        
        for i in range(n) :
            x1 , y1 , r1 = bombs[i]
            for j in range(n) :
                if i == j :
                    continue
                
                x2 , y2 , r2 = bombs[j]

                distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2)
                if distance <= r1 ** 2 :
                    hash_map[i].append(j)
        # DFS        
        # def dfs(cur_blast , visited) :
        #     visited.add(cur_blast)
        #     c = 1

        #     for i in hash_map[cur_blast] :
        #         if i not in visited :
        #             c += dfs(i , visited)
            
        #     return c
        
        # maxi = 0

        # for i in range(n) :
        #     visited = set()
        #     cur_blast = dfs(i , visited)

        #     if cur_blast > maxi :
        #         maxi = cur_blast
            
        # return maxi

        # BFS
        maxi = 0

        for i in range(n) :
            queue = [i]
            visited = set([i])
            c = 0

            while queue :
                cur_blast = queue.pop()
                c += 1
                for i in hash_map[cur_blast] :
                    if i not in visited :
                        visited.add(i)
                        queue.append(i)
            
            if c > maxi :
                maxi = c
        
        return maxi