class Solution:
    def canJump(self, nums: List[int]) -> bool:
        """
        each position is step count
        check if can reach last index
        Q: can you make less than steps jump

        main max position at any given point
        if any point, cur step or max cannot take forward => fail
        """

        maxPos = 0
        for i, num in enumerate(nums):
            maxPos = max(i+1+num, maxPos)
            if i < len(nums)-1 and maxPos <= i+1:
                return False

        return True
