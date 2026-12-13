class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        #running colletion with set
        st = set()
        ans = 0
        j = 0 
        
        for i in s :
            while i in st :
                st.discard(  s[j]  )
                j += 1
            st.add( i )
            ans = max( ans , len(st) )
        return ans 