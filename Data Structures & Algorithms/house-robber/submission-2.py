class Solution:
    def rob(self, nums: List[int]) -> int:
        result = 0
        map = {}

        def calculateRobbery(i):
            if i >= len(nums):
                return 0

            if i in map:
                return map.get(i)
            
            result = max(nums[i] + calculateRobbery(i+2), calculateRobbery(i+1))
            map[i] = result
            return result
        
        result = calculateRobbery(0)
        return result




