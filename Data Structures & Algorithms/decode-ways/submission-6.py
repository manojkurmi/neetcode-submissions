class Solution:
    def numDecodings(self, s: str) -> int:
        # dp2, dp1 = 0, 1
        # dp = 0
        # n = len(s)

        # for i in range(n-1, -1, -1):
        #     if s[i] == "0":
        #         dp = 0
        #     else:
        #         dp = dp1
            
        #     if i < n-1 and (s[i] == "1" or (s[i] == "2" and s[i+1] in "0123456")):
        #         dp += dp2
            
        #     dp2, dp1 = dp1, dp
        
        # return dp1

        memo = {}
        n = len(s)
        def helper(pos):
            if pos >= n:
                return 1
            if s[pos] == "0":
                return 0

            if pos not in memo:
                ways = helper(pos+1)
                if pos < n-1 and (s[pos] == "1" or (s[pos] == "2" and s[pos+1] in "0123456")):
                    ways += helper(pos+2)
                memo[pos] = ways

            return memo[pos]
        
        return helper(0)
