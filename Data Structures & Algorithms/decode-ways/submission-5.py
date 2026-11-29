class Solution:
    def numDecodings(self, s: str) -> int:
        dp2, dp1 = 0, 1
        dp = 0
        n = len(s)

        for i in range(n-1, -1, -1):
            if s[i] == "0":
                dp = 0
            else:
                dp = dp1
            
            if i < n-1 and (s[i] == "1" or (s[i] == "2" and s[i+1] in "0123456")):
                dp += dp2
            
            dp2, dp1 = dp1, dp
        
        return dp1