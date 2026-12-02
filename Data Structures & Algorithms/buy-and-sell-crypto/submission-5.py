class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res, min_num = 0, float("inf")
        for price in prices:
            if price < min_num:
                min_num = price
            res = max(res, price - min_num)
        return res
        
        