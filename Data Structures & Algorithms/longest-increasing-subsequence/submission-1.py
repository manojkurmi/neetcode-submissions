class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        memo = {}
        def helper(pos, prevVal):
            if pos == len(nums):
                return 0

            if (pos, prevVal) not in memo:
                # exclude
                exclude = helper(pos+1, prevVal)

                # include
                include = 1 + helper(pos+1, nums[pos]) if prevVal < nums[pos] else 0
                memo[(pos, prevVal)] = max(include, exclude)

            return memo[(pos, prevVal)]
            
        return helper(0, float('-inf'))
