class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        current = 0
        max_h = 0
        l = 0

        for r in range(len(prices)):

            if prices[r] < prices[l]:
                l = r
            

            current = prices[r] - prices[l]
            max_h = max(max_h, current)
        
        return max_h
        