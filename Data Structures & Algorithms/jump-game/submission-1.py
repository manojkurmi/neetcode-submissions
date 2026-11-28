class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        maxPos = 0
        for i, val in enumerate(nums):
            if maxPos < i:
                return False
            maxPos = max(maxPos, i+val)

        return True

