class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        values = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in values and i != values[diff]:
                return [values[diff], i]

            else:
                values[nums[i]] = i
