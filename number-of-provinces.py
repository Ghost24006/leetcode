from collections import deque
class Solution(object):
    def findCircleNum(self, isConnected):
        """
        :type isConnected: List[List[int]]
        :rtype: int
        """
        n = len(isConnected)
        province = 0
        visited = [False] * (n)

        
        for i in range(n) :
            if not visited[i] :
                province += 1

                q = deque()
                q.append(i)
                visited[i] = True

                while q :
                    e = q.popleft()

                    for node in range(n) :
                        if isConnected[e][node] == 1 and not visited[node] :
                            visited[node] = True
                            q.append(node)
        return province