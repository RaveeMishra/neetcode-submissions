class Solution:
    def minWindow(self, s: str, t: str) -> str:

        mpT = Counter( t )
        ans1 = 0 
        ans2 = len( s )
        mpS = Counter()
        left = 0
        ans = float("inf")
        sol = ""
        have = 0 
        need = len(mpT)

        for right , ch in enumerate( s ):
            
            if mpT[ch] == 0 :
                continue 

            mpS[ ch ] += 1 

            if mpS[ ch ] == mpT[ ch ] :
                have += 1 


            while left <= right and have == need :
                while mpT[s[left]] == 0 :
                    left += 1 

                if ans > right - left + 1 :
                    ans = right - left + 1 
                    ans1 = left 
                    ans2 = right + 1 

                mpS[ s[left] ] -= 1

                if mpS[ s[left] ] < mpT[ s[left ] ]:
                    have -= 1 
                    
                left += 1


        if ans == float("inf"):
            return ""
        else :
            return s[ ans1 : ans2 ]