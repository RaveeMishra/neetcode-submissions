class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleet = 0 
        df = list(zip( position , speed ))
        df.sort( reverse = True )
        tm = 0 
        for [ po , sp ] in df :
            remainDis = target - po 
            remaintm  =  remainDis / sp 
            if remaintm > tm :
                fleet += 1 
                tm = remaintm

        return fleet 