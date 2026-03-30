class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 1
        max_profit = 0
        while r < len(prices):
            buy = prices[l]
            sell = prices[r]
            if buy > sell:
                l = r
            else:
                profit = sell - buy
                max_profit = max(max_profit, profit)
            r += 1

        return max(max_profit, 0)