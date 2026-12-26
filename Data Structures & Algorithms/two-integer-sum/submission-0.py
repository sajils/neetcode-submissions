class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        newList = {}

        for i, num in enumerate(nums):
            complement = target - num

            if complement in newList:
                return [newList[complement], i]

            newList[num] = i