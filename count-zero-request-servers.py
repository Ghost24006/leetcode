class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        logs.sort(key = lambda x : x[1])
        
        
        sort_query = sorted(enumerate(queries) , key =  lambda x : x[1])

        res = [0] * len(queries)
        active = {}  

        l = r = 0          
        n_len = len(logs)  

        # Har query par sliding window chalana start kra
        for u , v in sort_query :
            n1 = v - x  # Window ka START time (Isse purane logs bahar nikalne hain)
            n2 = v      # Window ka END time (Is tak ke naye logs andar lene hain hash_map ke andr)

            # Naye logs window ke andar lenge
            # Jab tak log ka time window ke end (n2) se chota ya barabar hai, map mein count badhao
            while r < n_len and logs[r][1] <= n2 :
                t_id = logs[r][0]
                active[t_id] = active.get(t_id , 0) + 1
                r += 1  
            
            # Purane logs window se bahar pheko 
            # Jab tak log ka time window ke start (n1) se chota hai, wo expired hai, map se ghatao
            while l < n_len and logs[l][1] < n1 :
                t_id = logs[l][0]
                active[t_id] -= 1
                if active[t_id] == 0 :
                    del active[t_id] 
                
                l += 1  
            
            res[u] = n - len(active)
        
        return res
