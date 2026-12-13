class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        n = len( prices )

        low = 0

        if n == 0 :
            return 0

        profit = 0 

        for idx , num  in enumerate(prices) :
            
            if idx == 0 :
                low = prices[ 0 ] 
                continue 

            if low > num :
                low =  num 
            else :
                profit = max( profit , num - low )

        return profit 