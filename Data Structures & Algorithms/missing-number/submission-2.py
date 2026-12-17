class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        

        # since range goes from 0 to n-1, so we initialise the result with n.
        result = len(nums)

        for i in range(len(nums)):
            result += i - nums[i]
        return result
