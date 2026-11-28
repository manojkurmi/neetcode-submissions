class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m = len(board)
        n = len(board[0])
        visited = set()

        # remember the constraint that char cannot be used more than once
        def dfs(idx, r, c):
            if r < 0 or c < 0 or r >= m or c >= n or (r, c) in visited:
                return False
            if word[idx] != board[r][c]:
                return False
            if idx == len(word)-1:
                return True

            visited.add((r, c))
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                if(dfs(idx+1, r+dr, c+dc)):
                    return True
            
            # remember to remove the element as it is backtracking
            visited.remove((r, c))
            return False


        for r in range(m):
            for c in range(n):
                visited.clear()
                if dfs(0, r, c):
                    return True
        return False
