
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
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
                if nei not in visited:
                    dfs(nei, node)

        comps = 0
        for i in range(n):
            if i not in visited:
                comps += 1
                dfs(i, -1)
            
        return comps


    def countComponents_dsu(self, n: int, edges: List[List[int]]) -> int:

        comps = n
        parent = [i for i in range(n)]
        sizes = [1] * (n)

        def find(node):
            if parent[node] != node:
                parent[node] = find(parent[node])
            return parent[node]
        
        def merge(u, v):
            nonlocal comps
            pu = find(u)
            pv = find(v)
            if pu == pv:
                return
            
            comps -= 1
            
            if sizes[pu] > sizes[pv]:
                pu, pv = pv, pu
            
            parent[pu] = pv
            sizes[pv] += pu
        
        for u, v in edges:
            merge(u, v)
        
        return comps