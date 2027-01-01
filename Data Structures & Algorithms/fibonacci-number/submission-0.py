class Solution:
    def fib(self, n: int) -> int:
        
        def dp(i):
            if i == 0 : return 0
            if i == 1 : return 1

            return dp(i-1) + dp(i-2)
        
        return dp(n)

