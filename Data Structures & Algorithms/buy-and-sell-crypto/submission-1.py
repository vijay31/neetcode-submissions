class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buying = prices[0]
        selling = prices[0]
        profit = selling - buying

        for i in range(1, len(prices)):
            if prices[i] < buying:
                buying = prices[i]
                selling = prices[i]
            else:
                selling = max(selling, prices[i])
                profit = max(profit, selling-buying)
        return profit

