class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        count = 0
        multi = 1
        ans = [ 0 ] * len( nums ) 

        for i in nums :
            if i == 0 :
                count += 1 
            else :
                multi *= i
        
        if count >= 2 :
            return ans 
        elif count == 1 :
            for i , j in enumerate( nums ):
                if j == 0 :
                    ans[ i ] = multi 
        else :
            for i , j in enumerate( nums ):
                ans[ i ] = multi // j
        
        return ans 
