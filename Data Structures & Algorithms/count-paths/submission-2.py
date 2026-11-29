class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # memo = {}
        # def helper(i, j):
        #     if i == 1 and j == 1:
        #         return 1
        #     if i < 1 or j < 1:
        #         return 0

        #     if (i, j) not in memo:
        #         memo[(i, j)] = helper(i-1, j) + helper(i, j-1)

        #     return memo[(i,j)]
        
        # return helper(m, n)

        dp = [[0]*(n+1) for _ in range(m+1)]

        dp[1][1] = 1
        for i in range(1, m+1):
            for j in range(1, n+1):
                dp[i][j] += dp[i-1][j] + dp[i][j-1]
        
        return dp[-1][-1]
