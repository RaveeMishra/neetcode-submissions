class Solution:
    def encode(self, strs: List[str]) -> str:
        ans = ""
        for j , i in enumerate(strs) :
            p = len( i )
            ans += str( p ) + "#" + i
        return ans

    def decode(self, s: str) -> List[str]:
        n = ""
        row = ""
        numberOfChar = 0
        HeaderDecode = True 
        ans = []

        for idx , val in enumerate( s ):
            print( idx , val )

            if val == "#" and HeaderDecode == True :
                numberOfChar = int( n )
                n = ""
                row = ""
                if ( numberOfChar == 0 ):
                    ans.append("")
                    continue 
                else :
                    HeaderDecode = False  
            elif val != "#" and HeaderDecode == True :
                n += val 
            else :
                row += val 
                numberOfChar -= 1 

                if numberOfChar == 0 :
                    ans.append( row )
                    HeaderDecode = True 
        return ans 





