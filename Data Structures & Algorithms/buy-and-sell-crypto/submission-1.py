class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        a typical brute force would be 
        loop through prices
        have awhile loop inside
        the while loop goes to all the numbers ahead of current val and does this
        currentVal - futureNUmber = profit
        and it stores the max profit
        we keep doing that for all of them
        the thing is it would be repating sutff

        two pointer solution
        we have two pointers at index 0, 1

        """
        min_price = prices[0]
        max_profit = 0
        for price in prices:
            min_price = min(price, min_price)

            profit = price - min_price

            max_profit = max(profit, max_profit)
        
        return max_profit
