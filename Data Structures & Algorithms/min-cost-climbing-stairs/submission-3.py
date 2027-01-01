class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        totalCost = 0

        memo = defaultdict(int)

        def dp(i):
            if i >= len(cost):
                return 0
            
            if memo[i]:
                return memo[i]
            
            r = cost[i] + min(dp(i+1), dp(i+2))
            memo[i] = r
            return r

        return min(dp(0), dp(1))


            