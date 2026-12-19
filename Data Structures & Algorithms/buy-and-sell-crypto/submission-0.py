class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low, high  = 0,1
        res = 0
        while high < len(prices):
            diff = prices[high] - prices[low]
            
            if diff >= 0:
                res = max(res,diff)
            else:
                low = high
            high+=1
        return res
            