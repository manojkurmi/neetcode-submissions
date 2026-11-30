class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        """
        subarray with largest product.
        return product value
        input can have negative
        can input have zero: yes

        sol:

        """
        # kadane
        res = nums[0]
        curMax, curMin = 1, 1

        for num in nums:
            tmpMax = curMax
            curMax = max(curMax * num, curMin * num, num)
            curMin = min(tmpMax * num, curMin * num, num)
            res = max(res, curMax, curMin)
        
        return res
