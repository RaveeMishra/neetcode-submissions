class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stk = []
        n = len( temperatures )
        ans = [ 0 ] * n 
        for idx , temp in enumerate( temperatures) :
            if not stk :
                stk.append( idx )
            else :
                while stk and temperatures[ stk[ -1 ] ] < temp :
                    ans[ stk[ -1 ]  ] = idx - stk[ -1 ] 
                    stk.pop()
                stk.append( idx )

        return ans 