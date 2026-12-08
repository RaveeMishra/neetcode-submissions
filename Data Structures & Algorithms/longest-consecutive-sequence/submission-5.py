class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        n = set( nums )
        if len( nums ) == 0 :
            return 0 

        ans = 1
        for i in nums :
            if i-1 not in n:
                length = 1
                while i + 1 in n :
                    length += 1 
                    ans = max ( ans , length )
                    i += 1 
        return ans 
        