class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()

        for i, num in enumerate(nums):
            if(num > 0):
                break
            
            if i> 0 and nums[i-1] == num:
                continue

            left = i+1
            right = len(nums)-1
            while left < right:
                if nums[left] + nums[right]+num == 0:
                    r =  [num, nums[left], nums[right]]
                    result.append(r)
                    left += 1
                    right -= 1
                    while nums[left] == nums[left-1] and left < right:
                        left += 1
                if nums[left] + nums[right]+num > 0:
                    right -= 1
                if nums[left] + nums[right]+num < 0:
                    left += 1
        return result