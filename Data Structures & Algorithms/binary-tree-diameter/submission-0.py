# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        ans = 0 
        def fun( root ):  
            if not root :
                return 0  

            nonlocal ans   
            a = fun( root.left  )  
            b = fun( root.right )  
            ans = max( ans , a + b )
            return max( a , b ) + 1 
        fun( root )
        return ans