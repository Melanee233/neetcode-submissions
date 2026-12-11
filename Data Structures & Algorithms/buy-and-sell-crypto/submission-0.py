class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        max_profit = 0
        for i in range(len(prices)-1):
            max_val = max(prices[i+1:])
            max_profit = max(max_profit, max_val-prices[i])

        return max_profit
        