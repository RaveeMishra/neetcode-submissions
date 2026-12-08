class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        block = [[ set() for i in range( 3 ) ] for  j in range(3) ] 
        rows = [ set() for i in range( 9 )]
        cols = [ set() for i in range( 9 )]

        for idx , row in enumerate(board) :
            for idy , ele in enumerate(row) :
                if ele != "." :
                    if (ele not in rows[ idx ] ) and ( ele  not in cols[ idy ] ) and ( ele not in block[ idx // 3 ][ idy // 3 ] ) :
                        rows[ idx ].add( ele )
                        cols[ idy ].add( ele )
                        block[ idx // 3 ][ idy // 3 ].add( ele )
                    else :
                        return False 
        return True 



        


