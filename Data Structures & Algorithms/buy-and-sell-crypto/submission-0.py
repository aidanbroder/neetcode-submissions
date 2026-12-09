class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0

        for i in range(len(prices) - 1):
            curr_profit = 0
            days_held = 1
            
            while i + days_held < len(prices) and prices[i + days_held] > prices[i]:
                curr_profit = max(curr_profit, prices[i + days_held] - prices[i])
                days_held += 1

            max_profit = max(max_profit, curr_profit)

        return max_profit
