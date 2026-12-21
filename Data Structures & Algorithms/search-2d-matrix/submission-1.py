from bisect import bisect_right

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        idx = bisect_right( matrix , target , key = lambda x : x[0] )
        
        if idx == 0 :
            return False 
        
        if matrix[ idx - 1 ][ 0 ] == target :
            return True 
        
        idy = bisect_right( matrix[ idx - 1 ] , target )

        if idy <= len( matrix[ idx - 1 ] ) and matrix[ idx - 1 ][ idy -1 ] == target :
            return True 
        return False  