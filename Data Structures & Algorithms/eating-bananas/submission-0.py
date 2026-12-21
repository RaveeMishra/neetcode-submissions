class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        mx = max( piles )
        mn = 1 

        mxTime = len( piles )
        mnTime = sum( piles )

        if mnTime < h :
            return 1 

        def tme( num ):
            acc = 0
            for i in piles :
                if i % num == 0 :
                    acc += (i // num) 
                else :
                    acc += ((i // num) + 1 ) 
            return acc 

        ans = mnTime 
        while mn <= mx :
            md = ( mx + mn ) // 2 
            acc = tme( md )

            if acc <= h :
                ans = min( ans , md )
                mx = md - 1 
            else :
                mn = md + 1 

        return ans 



        