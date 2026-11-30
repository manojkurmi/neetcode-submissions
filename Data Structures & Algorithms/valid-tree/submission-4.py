class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # bfs
        if len(edges) > n-1:
            return False
        
        adj = defaultdict(list)
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        visited = set()
        q = deque([(0, -1)])
        visited.add(0)

        while q:
            node, parent = q.popleft()
            for nei in adj[node]:
                if nei == parent:
                    continue
                if nei not in visited:
                    visited.add(nei)
                    q.append((nei, node))
                else:
                    return False

        return len(visited) == n


    def validTree_dfs(self, n: int, edges: List[List[int]]) -> bool:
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