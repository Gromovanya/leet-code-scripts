class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_buy = prices[0]
        result = 0
        for price in prices:
            if min_buy > price:
                min_buy = price
            elif price - min_buy > result:
                result = price - min_buy
        return result


if __name__ == '__main__':
    print(Solution().maxProfit([7,1,5,3,6,4]))