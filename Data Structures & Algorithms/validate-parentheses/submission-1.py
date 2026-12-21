class Solution:
    def isValid(self, s: str) -> bool:
        
        stk = []
        mp = {  ')' : '('  ,  ']' :  '[' , '}' : '{' }
        for brac in s :
            if brac in '([{':
                stk.append( brac )
            else :
                if not stk :
                    return False 
                
                if ( brac in ')]}' and stk[ -1 ] == mp[ brac ] ): 
                    stk.pop()
                else :
                    return False 
        
        if stk :
            return False 
        else :
            return True 