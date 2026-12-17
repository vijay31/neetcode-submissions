class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0

        for i in range(32):
          bit = ((n >> i) & 1)
          if bit == 1:
            target = 31-i
            result += (2 ** target)
        
        return result
