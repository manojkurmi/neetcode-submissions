class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        """
        subsequence
        length of longest common subsequence
        """

        # memo = {}

        # def helper(p1, p2):
        #     if p1 >= len(text1) or p2 >= len(text2):
        #         return 0
            
        #     if text1[p1] == text2[p2]:
        #         match_len = (1 + helper(p1+1, p2+1))
        #     else:
        #         match_len = 0

        #     if (p1, p2) not in memo:
        #         memo[(p1, p2)] = max (match_len,
        #                     helper(p1+1, p2),
        #                     helper(p1, p2+1))

        #     return memo[(p1, p2)]

        # return helper(0, 0)

        ###############
        n1 = len(text1)
        n2 = len(text2)

        dp = [[0]*(n2+1) for _ in range(n1+1)]

        for i in range(1, n1+1):
            for j in range(1, n2+1):
                if text1[i-1] == text2[j-1]:
                    dp[i][j] = 1 + dp[i-1][j-1]
                else:
                    dp[i][j] = max(dp[i-1][j], dp[i][j-1])
        
        return dp[-1][-1]

