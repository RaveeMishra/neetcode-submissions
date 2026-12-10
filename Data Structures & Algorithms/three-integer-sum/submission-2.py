class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = []
        inp = sorted( nums )
        n = len( nums )

        if n < 3 :
            return []

        for idx , target in enumerate(inp) :

            if idx != 0 and inp[ idx - 1 ] == target :
                continue 

            if idx + 1 < n :
                left = idx + 1 
            else :
                return ans
            
            right = n - 1 
            while left < right :

                if inp[ left ] + inp[ right ] + target == 0 :
                    ans.append( [target , inp[ left ] , inp[ right ] ] )

                    left += 1 
                    while left < right and inp[ left - 1 ] == inp[ left ] :
                        left += 1 
                    
                    right -= 1  
                    while left < right and inp[ right + 1 ] == inp[ right ] :
                        right -= 1 

                elif inp[ left ] + inp[ right ] + target < 0 :
                    left += 1 
                
                else :
                    right -= 1 

        return  ans
