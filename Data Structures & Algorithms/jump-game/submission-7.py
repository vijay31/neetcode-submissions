class Solution:
    def canJump(self, nums: List[int]) -> bool:
        resultMap = {}

        def dp(i):
            if i in resultMap:
                return resultMap[i]

            if i >= len(nums)-1:
                return True        
            # max steps possible at this position

            for jump in range(1, nums[i]+1):
                if dp(i+jump):
                    return True
            resultMap[i] = False
            return False
        return dp(0)