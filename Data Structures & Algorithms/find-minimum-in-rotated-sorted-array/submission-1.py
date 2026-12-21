class Solution:
    def findMin(self, nums: List[int]) -> int:
        # a number is min if it is min from its neighbour 
        # a num is less than left end means min is that number or number left to it 
        # a num is grater than left end means min is that number or number right to it

        mn , mx = 0 , len( nums ) - 1 
        
        if ( mx - mn < 5 ):
            return min( nums )

        while mn <= mx :
            md = (mn + mx ) // 2 

            if md == len(nums ) -1 or ( nums[ md ] < nums[ md + 1 ] and nums[ md ] < nums[ md - 1 ] ):
                return nums[md ]

            if nums[ md ] > nums[ 0 ]:
                mn = md + 1 
            elif nums[ md ] == nums[ 0 ]:
                return nums[ 0 ]
            else :
                mx = md -1 

        return 0 