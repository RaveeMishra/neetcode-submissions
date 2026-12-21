class Solution:
    def isValid(self, s: str) -> bool:
        
        stk = []
        for brac in s :
            if brac in '([{':
                stk.append( brac )
            else :
                if not stk :
                    return False 
                
                if ( brac == ')' and stk[ -1 ] == '(' ) or \
                   ( brac == ']' and stk[ -1 ] == '[' ) or \
                   ( brac == '}' and stk[ -1 ] == '{' ) : 
                    stk.pop()
                else :
                    return False 
        
        if stk :
            return False 
        else :
            return True 