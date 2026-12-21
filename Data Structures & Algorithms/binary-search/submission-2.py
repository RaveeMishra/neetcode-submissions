from bisect import bisect_left 
class Solution:
    def search(self, nums: List[int], target: int) -> int:

        def ser(  i , j ):
            p = j - i + 1 
            if p < 5 :
                for idx , nm  in enumerate(nums[ i : j + 1 ]):
                    if nm == target :
                        return idx + i 
                else :
                    return -1 
            else :
                if target == nums[ p // 2 ]:
                    return p // 2 
                elif target < nums[ p // 2 ] :
                    return ser( i , (p//2) - 1  )
                else :
                    return ser( ( p // 2 ) + 1 , j )
        
        return ser( 0 , len( nums ) - 1  ) 