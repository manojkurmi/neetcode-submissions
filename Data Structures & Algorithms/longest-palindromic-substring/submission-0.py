class Solution:
    def longestPalindrome(self, s: str) -> str:
        """
        longest substring which is paliindrome

        sol:
        1. for each starting position, do the search: O(n^3)
        2. for each position, expand both side and check for palindrome: O(n^2)
        would go with 2
        """

        def checkPalindrom(le, ri):
            res = [0, -1]
            while le >= 0 and ri < len(s) and s[le] == s[ri]:
                res = [le, ri]
                le -= 1
                ri += 1

            return res

        
        maxPalin = (0,0)
        maxPalinLen = 1
        for i in range(len(s)):
            palin = checkPalindrom(i, i)
            if maxPalinLen < (palin[1] - palin[0] + 1):
                maxPalin = palin
                maxPalinLen = (palin[1] - palin[0] + 1)
            palin = checkPalindrom(i, i+1)
            if maxPalinLen < (palin[1] - palin[0] + 1):
                maxPalin = palin
                maxPalinLen = (palin[1] - palin[0] + 1)

        return s[maxPalin[0]:maxPalin[1]+1]
