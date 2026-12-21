# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        
        if (not head ) or ( not head.next ):
            return False 

        slow = head.next
        fast = head.next.next

        ans = 0
        while( slow != fast ):
            slow = slow.next

            if ( not fast ) or (not fast.next) :
                return False 

            fast = fast.next.next
            ans += 1 

        return True 
