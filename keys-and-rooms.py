from collections import deque
class Solution(object):
    def canVisitAllRooms(self, rooms):
        """
        :type rooms: List[List[int]]
        :rtype: bool
        """
        n = len(rooms)
        visited = [False] * (n)

        q = deque([0])
        visited[0] = True
        while q :
            e = q.popleft()

            for k in rooms[e] :
                if not visited[k] :
                    q.append(k)
                    visited[k] = True
        for i in range(1 , n) :
            if visited[i] == False :
                return False
        return True