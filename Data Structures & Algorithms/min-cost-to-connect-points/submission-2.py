class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        if n==0:
            return 0
        
        min_cost = [float("inf")] * n
        min_cost[0]  = 0
        visited = [False] * n
        total = 0

        for _ in range(n):
            current = -1
            for i in range(n):
                if not visited[i] and (current==-1 or min_cost[i] < min_cost[current]):
                    current = i
            visited[current] = True
            total += min_cost[current]
            x, y = points[current]

            for i in range(n):
                if not visited[i]:
                    distance = abs(x-points[i][0])+abs(y-points[i][1])
                    min_cost[i] = min(min_cost[i], distance)
        
        return total