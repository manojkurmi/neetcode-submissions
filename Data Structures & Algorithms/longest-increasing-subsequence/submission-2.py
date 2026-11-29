class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # memo = {}
        # def helper(pos, prevVal):
        #     if pos == len(nums):
        #         return 0

        #     if (pos, prevVal) not in memo:
        #         # exclude
        #         exclude = helper(pos+1, prevVal)

        #         # include
        #         include = 1 + helper(pos+1, nums[pos]) if prevVal < nums[pos] else 0
        #         memo[(pos, prevVal)] = max(include, exclude)

        #     return memo[(pos, prevVal)]
            
        # return helper(0, float('-inf'))


        n = len(nums)
        dp = [1] * n
        maxSeq = 1
        for i in range(n-2, -1, -1):
            for j in range(i+1, n):
                dp[i] = max(dp[i], 1+dp[j] if nums[i]<nums[j] else 0)
            maxSeq = max(maxSeq, dp[i])
        
        return maxSeq