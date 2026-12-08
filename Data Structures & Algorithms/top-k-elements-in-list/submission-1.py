class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        mp = Counter( nums )

        ans = mp.most_common( k )

        return [ i for i , j in ans ] 
        