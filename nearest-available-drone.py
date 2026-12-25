class Solution:
    def nearestDrone(self, drones: list[list[int]], target: list[int]) -> int:
        mini = float("inf")
        ans = -1 
        for i in range(len(drones)) :
            dis = abs(drones[i][0] - target[0]) + abs(drones[i][1] - target[1])
            if dis <= drones[i][2] :
                if dis < mini :
                    mini = dis
                    ans = i
        return ans