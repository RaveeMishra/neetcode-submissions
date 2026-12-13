class Solution:
    def trap(self, height: List[int]) -> int:
        stk = []
        water = 0 

        for idx , hei in enumerate( height ) :

            grd = 0

            while len( stk ) != 0 :
                heiLeft , idLeft = stk[ -1 ]
                
                # if element is smaller then only append
                if heiLeft > hei :
                    water += ( ( hei - grd ) * ( idx - idLeft - 1 ) )
                    stk.append( (hei , idx ) )
                    break 
                
                water += ( heiLeft - grd ) * ( idx - idLeft - 1 )
                grd = heiLeft 
                stk.pop()

            if len( stk ) == 0 :
                stk.append( ( hei , idx ) )

            # print( "*" * 20 )
            # print( idx , hei )

            # for i , j  in enumerate( stk ):
            #     print(  j )
            
            # print( "water is :" , water )
            # print( "*" * 20 )
            
        return water 
