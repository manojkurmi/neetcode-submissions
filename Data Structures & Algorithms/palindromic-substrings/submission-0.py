class Solution:
    def countSubstrings(self, s: str) -> int:
        """
        num of substrings s that are palindromes
        """

        def palin(le, ri):
            count = 0
            while le >= 0 and ri < len(s) and s[le] == s[ri]:
                count += 1
                le -= 1
                ri += 1
            return count
        
        palinCount = 0
        for i in range(len(s)):
            palinCount += palin(i,i) + palin(i, i+1)
        
        return palinCount

                