class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left , right = 0 , len( heights ) -1 
        water = 0

        while left < right :
            hei = min ( heights[ left ] , heights[ right ] )
            water = max( water , hei * ( right - left ) )

            if heights[ left ] < heights[ right ] :
                left += 1 
                while left < right and heights[ left ] < hei :
                    left += 1
            else :
                right -= 1 
                while left < right and heights[ right ] < hei :
                    right -= 1
        
        return water 