class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        """
        unlimited amount of coins
        """

        memo = {}
        def helper(idx, amount):
            if amount == 0:
                return 0
            if amount < 0 or idx >= len(coins):
                return float('inf')
            
            if(idx, amount) not in memo:
                memo[(idx, amount)] =  min(
                    1 + helper(idx, amount - coins[idx]),
                    helper(idx+1, amount)
                )
            return memo[(idx, amount)]
        
        val = helper(0, amount)
        return val if val != float('inf') else -1
