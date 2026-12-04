class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        # code here
        visited=set()
        def fun(node,path):
            if node in path:
                return True
            if node in visited:
                return False
            visited.add(node)
            path.add(node)
            for nei in adj[node]:
                if fun(nei,path):
                    return True
            path.remove(node)
            return False
        for i in range(len(adj)):
            if fun(i,set()):
                return True
        return False
