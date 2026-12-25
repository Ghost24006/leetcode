class Solution:
    def busiestServers(self, k: int, arrival: list[int], load: list[int]) -> list[int]:

        # server_free_time = [0] * k
        # request_counts = [0] * k
        
        # for i in range(len(arrival)):
        #     curr_arrival = arrival[i]
        #     curr_load = load[i]
            
        #     preferred_server = i % k
        #     found_server = -1
            
    
        #     for j in range(k):
        #         server_id = (preferred_server + j) % k
                
    
        #         if server_free_time[server_id] <= curr_arrival:
        #             found_server = server_id
        #             break
            
    
        #     if found_server != -1:
        #         request_counts[found_server] += 1
        #         server_free_time[found_server] = curr_arrival + curr_load
                
    
        # max_requests = max(request_counts)
        
        # return [i for i in range(k) if request_counts[i] == max_requests]
        free = list(range(k))

        handled, busy = [], []
        for i, (t, d) in enumerate(zip(arrival, load)):
            while busy and busy[0][0] <= t:
                heappush(free, i + (heappop(busy)[1] - i) % k)
            if free:
                x = heappop(free) % k
                heappush(busy, (t + d, x))
                handled.append(x)

        return multimode(handled)