class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        ret = {}

        for i in range(len(nums)):
            if target - nums[i] in ret:
                return [ret[target - nums[i]], i]
            else:
                ret[nums[i]] = i
        