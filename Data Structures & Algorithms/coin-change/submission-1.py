class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        """
        unlimited amount of coins
        """

        # memo = {}
        # def helper(idx, amount):
        #     if amount == 0:
        #         return 0
        #     if amount < 0 or idx >= len(coins):
        #         return float('inf')
            
        #     if(idx, amount) not in memo:
        #         memo[(idx, amount)] =  min(
        #             1 + helper(idx, amount - coins[idx]),
        #             helper(idx+1, amount)
        #         )
        #     return memo[(idx, amount)]
        
        # val = helper(0, amount)
        # return val if val != float('inf') else -1

        dp = [float('inf')] * (amount+1)
        dp[0] = 0
        for a in range(1, amount+1):
            for c in coins:
                if (a-c) >= 0:
                    dp[a] = min (dp[a], 1 + dp[a-c])
        
        return dp[amount] if dp[amount] != float('inf') else -1

