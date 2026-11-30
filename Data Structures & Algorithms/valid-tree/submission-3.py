class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # dfs
        if len(edges) > n-1:
            return False
        
        adj = defaultdict(list)
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        visited = set()

        def dfs(node, parent):

            visited.add(node)

            for nei in adj[node]:
                if nei == parent:
                    continue
                if not nei in visited:
                    if not dfs(nei, node):
                        return False
            
            return True
        
        dfs(0, -1)
        return len(visited) == n