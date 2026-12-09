import heapq
class Solution:
    def findMinCycle(self, adj: list[list[list[int]]]) -> int:
        # code here
        ans=float('inf')
        n=len(adj)
        for u in range(n):
            for v,w in adj[u]:
                dist=[float('inf')]*n
                dist[u]=0
                pq=[(0,u)]
                while pq:
                    wei,node=heapq.heappop(pq)
                    if wei>dist[node]:
                        continue
                    for nxt,wt in adj[node]:
                        if ((node==u and nxt==v and w==wt) or (node==v and nxt==u and wt==w)):
                            continue
                        new_dist=wt+wei
                        if new_dist<dist[nxt]:
                            dist[nxt]=new_dist
                            heapq.heappush(pq,(new_dist,nxt))
                if dist[v]!=float('inf'):
                    ans=min(ans,dist[v]+w)
        return ans
