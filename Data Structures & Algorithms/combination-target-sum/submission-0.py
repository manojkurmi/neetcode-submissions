class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        """
        return pair of numbers which sums to target
        numbers can repeat
        return unique combinations
            keep item in set sorted for uniqueness

        sol:
        choice of pick and element or not at each postion

        """

        res = set()
        path = []

        def helper(pos, target):
            if target < 0 or pos >= len(nums):
                return

            path.append(nums[pos])
            if target == nums[pos]:
                res.add(tuple(path))
            else:
                helper(pos, target - nums[pos])
            path.pop()
            helper(pos+1, target)

        
        nums.sort()
        helper(0, target)
        return [list(val) for val in res]


"""
return list instead of set

"""