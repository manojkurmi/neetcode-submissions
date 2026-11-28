class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        """
        subarray with largest sum
        can contain negative nums

        to include sum upto now or not
        """

        maxSum = float('-inf')
        curSum = float('-inf')

        for num in nums:
            curSum = max(curSum+num, num)
            maxSum = max(maxSum, curSum)
        
        return maxSum


