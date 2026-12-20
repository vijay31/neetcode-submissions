class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        resultMap = {}

        def dp(amount):
            if amount == 0:
                return 0
            if amount in resultMap:
                return resultMap[amount]
            result = 1e9
            for coin in coins:
                if amount-coin >= 0:
                    result = min(result, 1+dp(amount-coin))
                    resultMap[amount] = result
            return result
                
        minCoins = dp(amount)
        return -1 if minCoins >= 1e9 else minCoins