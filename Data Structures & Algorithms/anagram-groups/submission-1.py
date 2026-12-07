class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mp = defaultdict(type( [] ))
        for i in strs :
            m = tuple( sorted(i) ) 
            mp[ m ].append( i )
        
        ans = []
        for i in mp :
            ans.append( mp[i] )
        
        return ans
