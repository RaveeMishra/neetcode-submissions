from collections import defaultdict 
from bisect import bisect_right 

class TimeMap:

    def __init__(self):
        self.mp = defaultdict( list )

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.mp[ key ].append([ timestamp , value ])

    def get(self, key: str, timestamp: int) -> str:
        idx = bisect_right( self.mp[ key ] , timestamp , key = lambda x : x[0]  )
        if idx == 0 :
            return ""
        else :
            return  self.mp[ key ][ idx - 1 ][ 1 ]