class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        le = 0
        res = 0
        state = defaultdict(int)

        for ri in range(len(s)):
            state[s[ri]] += 1
            while (ri - le + 1 - max(state.values())) > k:
                state[s[le]] -= 1
                le += 1
            
            res = max(res, ri-le+1)
        
        return res