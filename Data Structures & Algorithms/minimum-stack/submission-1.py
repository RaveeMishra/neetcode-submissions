class MinStack:

    def __init__(self):
        self.minStk = []
        self.minKeep = []

    def push(self, val: int) -> None:
        self.minStk.append( val )
        if ( not self.minKeep ) or ( ( self.minKeep) and self.minKeep[ -1 ] >= val ) :
            self.minKeep.append( val )
        else :
            self.minKeep.append( self.minKeep[ -1 ] )

    def pop(self) -> None:
        self.minStk.pop()
        self.minKeep.pop()

    def top(self) -> int:
        return self.minStk[ -1 ]

    def getMin(self) -> int:
        return self.minKeep[ -1 ]

