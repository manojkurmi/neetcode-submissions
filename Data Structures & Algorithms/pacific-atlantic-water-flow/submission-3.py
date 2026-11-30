class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        M = len(heights)
        N = len(heights[0])

        pacific_visited = set()
        atlantic_visited = set()
        
        def dfs(r, c, prevVal, visited):
            if r < 0 or c < 0 or r >= M or c >= N:
                return
            if heights[r][c] < prevVal:
                return
            if (r, c) in visited:
                return
            
            visited.add((r, c))
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                dfs(r + dr, c + dc, heights[r][c], visited)

        # pacific
        for c in range(N):
            dfs(0, c, float('-inf'), pacific_visited)
        for r in range(M):
            dfs(r, 0, float('-inf'), pacific_visited)

        # atlantic
        for c in range(N):
            dfs(M-1, c, float('-inf'), atlantic_visited)
        for r in range(M):
            dfs(r, N-1, float('-inf'), atlantic_visited)

        return list(pacific_visited.intersection(atlantic_visited))

