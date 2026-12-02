class Solution:
    def isBipartite(self, adj: list[list[int]]) -> bool:
        # code here
        colors=[-1]*len(adj)
        def fun(node,c):
            colors[node]=c
            for nei in adj[node]:
                if colors[nei]==-1:
                    if not fun(nei,1-c):
                        return False
                elif colors[nei]==c:
                    return False
            return True
        return fun(0,0)
