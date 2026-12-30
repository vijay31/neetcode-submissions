class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        res = 0
        current = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                current += 1
            else:
                res = max(res, current)
                current = 0
        res = max(res, current)
        return res

