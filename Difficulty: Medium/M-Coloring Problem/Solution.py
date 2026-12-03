class Solution:
    def graphColoring(self, adj, m):
        # code here
        n=len(adj)
        colors=[-1]*n
        def fun(node):
            if node==n:
                return True
            for col in range(m):
                valid=True
                for nei in adj[node]:
                    if colors[nei]==col:
                        valid=False
                        break
                if valid:
                    colors[node]=col
                    if fun(node+1):
                        return True
                    colors[node]=-1
            return False
        return fun(0)
