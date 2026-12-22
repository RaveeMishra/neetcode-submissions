# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        ans = [ 0 , True ]
        def fun( root , ans ):
            if not ans[1] :
                return ans[0]

            if not root :
                return 0

            a = fun( root.left , ans  )
            b = fun( root.right, ans  )
            if abs( a - b ) > 1 :
                ans[1] = False
                return ans[0]
            else  :
                return max( a , b ) + 1 
            
        fun( root , ans )

        return ans[ 1 ]