class Solution:
    def findMin(self, nums: List[int]) -> int:
        # a number is min if it is min from its neighbour 
        # a num is less than left end means min is that number or number left to it 
        # a num is grater than left end means min is that number or number right to it

        mn , mx = 0 , len( nums ) - 1 

        ans = nums[0]
        
        if ( mx - mn < 5 ):
            return min( nums )

        while mn <= mx :
            md = (mn + mx ) // 2 

            if nums[ md ] < nums[ 0 ]:
                if nums[ md ] > nums[ md - 1 ] :
                    ans = min( ans , nums[md] )
                    mx = md - 1 
                else :
                    return nums[md] 
            else :
                mn = md + 1 

        return ans 