class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        def binarySearch(t):
            l,r = 0, len(numbers)-1
            while l <= r:
                mid = (l+r+1)//2
                if numbers[mid] == t:
                    return mid

                if t < numbers[mid]:
                    r = mid-1
                else:
                    l = mid+1
            return None


        
        for i in range(len(numbers)):
            t = target-numbers[i]
            r = binarySearch(t)
            if r:
                return [i+1, r+1]
