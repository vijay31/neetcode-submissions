class Solution:
    def countBits(self, n: int) -> List[int]:
        
        result = [0 for i in range(n+1)]
        for i in range(n+1):
            num = i
            while num:
                num = num & (num-1)
                result[i] = result[i]+1
        return result