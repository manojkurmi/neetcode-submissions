class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = [[] for i in range(numCourses)]
        for u, v in prerequisites:
            adj[u].append(v)
        
        visited = {}
        topo = []
        def dfs(node):
            if node in visited:
                return visited[node]
            
            visited[node] = True
            for nei in adj[node]:
                if dfs(nei):
                    return True
            visited[node] = False
            topo.append(node)

        for node in range(numCourses):
            if dfs(node):
                return False

        return True
