class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        mp = defaultdict( int )
        
        for i in nums:
            mp[ i ] += 1 
            ans = []

        for i in mp :
            ans.append([ mp[i] , i ])

        pq = sorted( ans , reverse = True )

        ans = []
        for i , j in pq[ : k ]:
            ans.append( j )

        return ans 
        