class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        window = set()


        l = 0
        current = 0
        max_p = 0

        for r in range(len(prices)):

            if prices[r] < prices[l]:
                l = r


            current = prices[r] - prices[l] 
            max_p = max(current, max_p)
        
        return max_p
        
        


