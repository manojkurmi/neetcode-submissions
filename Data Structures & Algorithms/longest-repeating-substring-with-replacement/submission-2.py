class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        le = 0
        count = defaultdict(int)

        res = 0
        maxf = 0

        for ri in range(len(s)):
            count[s[ri]] += 1
            maxf = max(maxf, count[s[ri]])

            while (ri-le+1 - maxf) > k:
                count[s[le]] -= 1
                le += 1
            
            res = max(res, ri-le+1)
        
        return res
