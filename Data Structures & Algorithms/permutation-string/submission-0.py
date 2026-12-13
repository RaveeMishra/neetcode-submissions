class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        mpGiven = {}

        for i in s1:
            mpGiven[ i ] = mpGiven.get( i , 0 ) + 1 

        mp = {}
        left = 0 
        for right , ch in enumerate( s2 ):
            mp[ ch ]  = mp.get( ch , 0 ) + 1 

            if right - left + 1 > len( s1 ):
                mp[ s2[left ] ] -= 1 
                if mp[ s2[left ] ] == 0 :
                    del mp[ s2[left ] ]
                left += 1 

            if right - left + 1  == len( s1 ):

                # print( "*" * 20 )

                # print( "mp is :" , mp )
                # print( "mpGiven is :" , mpGiven )

                # print( "*" * 20 )


                if mpGiven == mp :
                    return True 
            
        return False 