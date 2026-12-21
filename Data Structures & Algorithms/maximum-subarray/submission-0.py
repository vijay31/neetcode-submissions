class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        result = max(nums)
        currentSum = 0

        for i in range(len(nums)):
            if nums[i] + currentSum < 0:
                currentSum = 0
            else:
                currentSum += nums[i]
                result = max(result, currentSum)

        return result