class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numToIndex = {}

        for i in range(len(nums)):
            complement = target - nums[i]

            if complement in numToIndex:
                result = [numToIndex[complement], i]
                return result

            numToIndex[nums[i]] = i