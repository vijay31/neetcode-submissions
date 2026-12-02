class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = [0]*len(nums)
        prefix = [0]*len(nums)
        suffix = [0]*len(nums)

        prefix[0] = 1
        suffix[-1] = 1

        for i in range(1, len(nums), 1):
            prefix[i] = nums[i-1]*prefix[i-1]

        for i in range(len(nums)-2, -1, -1):
            suffix[i] = nums[i+1]*suffix[i+1]

        for i in range(len(result)):
            result[i] = prefix[i]*suffix[i]
        return result
