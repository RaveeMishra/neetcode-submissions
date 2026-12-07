class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {} 

        for i in strs :
            m = "".join( sorted(i) )
            if m in res :
                res[ m ].append( i )
            else :
                res[ m ] = [ i ]
        
        ans = []
        
        for i in res :
            ans.append( res[ i ] ) 
        
        return ans 

        