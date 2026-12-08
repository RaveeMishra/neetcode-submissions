class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        parent = [ i for i , j in enumerate(nums) ]
        s = collections.defaultdict( int )
        for i , j in enumerate( nums ):
            s[ j ] = i 

        def findParent( i ):
            if parent[ i ] == i :
                return i 
            else :
                parent[ i ] = findParent( parent[i] )
                return parent[ i ]

        def union( i , j ):
            a = findParent( i )
            b = findParent( j )

            if nums[ a ] < nums[ b ]:
                b , a = a , b

            parent[ a ] = b 

            return findParent( a )
            
        for i , j in enumerate( nums ):
            if j-1 in s :
                union( s[j -1] , i )

        ans = 0 

        for i , j in enumerate( parent ):
            j = findParent( j )
            ans = max( abs( nums[i] - nums[j] ) + 1 , ans )

        return ans         



