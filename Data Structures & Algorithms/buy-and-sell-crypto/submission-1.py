class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        trans = 0
        min_price = prices[0]
        n = len(prices)
        for i in range(1,n) :
            price = prices[i]
            trans = max(price - min_price , trans)
            print(trans)
            if price <= min_price :
                min_price = price
        return trans

            