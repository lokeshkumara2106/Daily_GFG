from collections import deque
class Solution:
    def shortCycle(self, adj: list[list[int]]) -> int:
        # code here
        v=len(adj)
        ans=float('inf')
        for start in range(v):
            q=deque([start])
            parent=[-1]*v
            dis=[-1]*v
            dis[start]=0
            while q:
                node=q.popleft()
                for nei in adj[node]:
                    if dis[nei]==-1:
                        dis[nei]=dis[node]+1
                        parent[nei]=node
                        q.append(nei)
                    elif nei!=parent[node]:
                        ans=min(ans,dis[nei]+dis[node]+1)
        return -1 if ans==float('inf') else ans
