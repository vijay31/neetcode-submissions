class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = max(nums)

        minSum, maxSum = 1, 1

        for num in nums:
            if num == 0:
                minSum, maxSum = 1, 1
            
            temp = maxSum * num
            maxSum = max(temp, minSum * num, num)
            minSum = min(temp, minSum * num, num)
            res = max(res, maxSum)
        return res