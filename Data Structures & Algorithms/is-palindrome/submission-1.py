class Solution:
    def isPalindrome(self, s: str) -> bool:
        inp = ""
        for i in s :
            if ( ord(i) <= ord("Z") and ord(i) >= ord("A") ):
                inp += i.lower()
            elif ( ord(i) <= ord("z") and ord(i) >= ord("a") ):
                inp += i
            elif ( ord(i) >= ord("0") and ord(i) <= ord("9") ):
                inp += i
        

        pni = inp[ ::-1]

        if pni == inp :
            return True 
        else :
            return False 
        