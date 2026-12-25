from collections import deque
class Solution(object):
    def validPath(self, n, edges, source, destination):
        """
        :type n: int
        :type edges: List[List[int]]
        :type source: int
        :type destination: int
        :rtype: bool
        """
        adj_list = [[] for _ in range(n)] # n for 0-based graph and n+1 for 1 based graph

        for u , v in edges :
            adj_list[u].append(v)
            adj_list[v].append(u)

        def check_path (n , source , destination , adj_list) :
            if source == destination :
                return True
            visited = [0] * n
            q = deque()
            q.append(source)
            visited[source] = 1
            while q :
                e = q.popleft()
                for adj_vertex in adj_list[e] :
                    if visited[adj_vertex] == 0 :
                        if adj_vertex == destination :
                            return True
                        q.append(adj_vertex)
                        visited[adj_vertex] = 1
            return False
        return check_path( n , source , destination , adj_list)
        