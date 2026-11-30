
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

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