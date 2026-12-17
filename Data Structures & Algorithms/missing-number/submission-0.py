class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        length = len(nums)
        expected = length * (length + 1) // 2
        currentSum = 0

        for num in nums:
            currentSum += num

        return expected - currentSum
