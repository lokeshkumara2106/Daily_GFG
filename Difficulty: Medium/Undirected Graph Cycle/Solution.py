class Solution:
    def isCycle(self, adj: list) -> bool:
        visited = set()
        def fun(node, parent):
            visited.add(node)
            for nei in adj[node]:
                if nei not in visited:
                    if fun(nei, node):
                        return True
                elif nei != parent:
                    return True
            return False
        # Check all connected components
        for i in range(len(adj)):
            if i not in visited:
                if fun(i, -1):
                    return True
        return False
