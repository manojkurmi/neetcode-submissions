class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        
        def buildTrie(root, word):
            for ch in word:
                if ch not in root:
                    root[ch] = {}
                root = root[ch]
            root["_end"] = True

        root = {}
        for word in words:
            buildTrie(root, word)

        M = len(board)
        N = len(board[0])
        visited = set()
        res = set()

        def dfs(r, c, root, word):
            if r < 0 or c < 0 or r >= M or c >= N or (r, c) in visited:
                return

            ch = board[r][c]
            if ch not in root:
                return

            root = root[ch]
            word.append(ch)

            if "_end" in root:
                res.add("".join(word))

            visited.add((r, c))
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                dfs(r+dr, c+dc, root, word)
            visited.remove((r, c))
            word.pop()

        for r in range(M):
            for c in range(N):
                dfs(r, c, root, [])

        return list(res)


"""
why does it fail with only one element in the word and board
"""
