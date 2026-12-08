from typing import List

class Solution:
    def maxProfit(self, prices: List[int], fee: int) -> int:
        # cash: max profit at the end of the day if we DO NOT hold a stock
        # hold: max profit at the end of the day if we DO hold a stock
        cash = 0
        hold = -prices[0]  # We buy the stock on day 0
        
        for price in prices[1:]:
            # Either keep the cash we had, or sell the stock we were holding today (pay the fee)
            cash = max(cash, hold + price - fee)
            
            # Either keep holding the stock, or buy today using our current cash
            hold = max(hold, cash - price)
            
        return cash
