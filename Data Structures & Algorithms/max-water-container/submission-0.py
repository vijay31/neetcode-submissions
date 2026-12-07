class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxArea = 0

        left = 0
        right = len(heights)-1

        while left < right :
            height = min(heights[right], heights[left])
            width = right-left
            maxArea = max(maxArea, height*width)
            if heights[right] >  heights[left]: 
                left += 1
            elif heights[right] <=  heights[left]: 
                right -= 1
        
        return maxArea