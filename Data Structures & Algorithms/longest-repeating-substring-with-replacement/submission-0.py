class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        mp = {}
        left  =  0
        ans = 0 
        for right , ch in enumerate( s ) :
            mp[ ch ] = mp.get( ch , 0 ) + 1 

            while left <= right and ( ( right + 1 - left - max( mp.values() , default = 0 ) ) > k ):
                mp[ s[left] ] -= 1
                left += 1 
            
            ans = max( ans , right - left + 1 )
        return ans
