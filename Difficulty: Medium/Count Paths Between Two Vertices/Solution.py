from collections import deque
class Solution:
    def countPaths(self, adj, u, v):
        n = len(adj)
        MOD = 10**9 + 7
        indegree = [0] * n
        for i in range(n):
            for nei in adj[i]:
                indegree[nei] += 1
        q = deque()
        for i in range(n):
            if indegree[i] == 0:
                q.append(i)
        ways = [0] * n
        ways[u] = 1
        while q:
            node = q.popleft()
            for nei in adj[node]:
                ways[nei] = (ways[nei] + ways[node]) % MOD
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    q.append(nei)
        return ways[v]
