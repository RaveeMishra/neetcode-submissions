class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        n = len( nums )
        if( n == 1 ):
            return 1 
        elif( n == 0 ): 
            return 0
        

        parent = [ i for i , j in enumerate(nums) ]
        s = {}
        sz = [ 1 for i in nums ] 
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

            if a == b :
                return a
            elif sz[ a ] < sz[ b ]:
                b , a = a , b
            sz[ a ] = sz[ a ] + sz[ b ]
            parent[ b ] = a 


            
        for j , i in  s.items() :
            if j-1 in s :
                union( s[j -1] , i )


        ans = max( sz )

        return ans         



