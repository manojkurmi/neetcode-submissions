class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        # build map
        adj = {ch : set() for word in words for ch in word}

        for i in range(1, len(words)):
            w1, w2 = words[i-1], words[i]
            if len(w1) > len(w2) and w1.startswith(w2):
                return ""
            for j in range(min(len(w1), len(w2))):
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break

        # traverse and create topo sort
        visited = {}
        res = []
        def dfs(node):
            if node in visited:
                return visited[node]

            visited[node] = True
            for nei in adj[node]:
                if dfs(nei):
                    return True

            res.append(node)
            visited[node] = False

        for node in adj:
            if dfs(node):
                return ""
        
        return "".join(res[::-1])

