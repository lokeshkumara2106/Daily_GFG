from collections import deque
class Solution:
    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:
        # code here
        n = len(adj)
        dist = [-1] * n
        q = deque([u])
        dist[u] = 0
        while q:
            node = q.popleft()
            if node == v:
                return dist[node]
            for neighbor in adj[node]:
                if dist[neighbor] == -1:
                    dist[neighbor] = dist[node] + 1
                    q.append(neighbor)
        return -1
