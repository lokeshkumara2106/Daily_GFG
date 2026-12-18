import heapq
class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:
        n = len(adj)
        def dijkstra(start):
            dist = [float('inf')] * (n + 1)
            dist[start] = 0
            pq = [(0, start)]
            while pq:
                d, u = heapq.heappop(pq)
                if d != dist[u]:
                    continue
                for v, w in adj[u - 1]:
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        heapq.heappush(pq, (nd, v))
            return dist
        # Calculate shortest distances from destination
        dist = dijkstra(dest)
        if dist[src] == float('inf'):
            return [-1]
        path = [src]
        curr = src
        while curr != dest:
            candidates = []
            for nei, wt in adj[curr - 1]:
                if wt + dist[nei] == dist[curr]:
                    candidates.append(nei)
            curr = min(candidates)
            path.append(curr)
        return path
