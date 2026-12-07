class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        # diff -> ind 
        mp = {} 

        for i , j in enumerate( nums ):
            # looking for 
            diff = target - j 
            
            # if gets the ans 
            if diff in mp :
                return [ mp[ diff ] , i ]

            # else store the current number 
            mp[ j ] = i

        # if no match 
        return [ -1 , -1 ]


