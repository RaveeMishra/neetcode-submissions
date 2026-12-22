# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # found the middle 
        if not head :
            return head 

        slow = head 
        fast = head

        if not fast.next :
            return

        fast = fast.next

        while fast and fast.next :
            slow = slow.next 
            fast = fast.next.next  
        


        # split it 
        node1 = head 
        node2 = slow.next 
        slow.next = None

        # reverse the other half 
        dummy = ListNode( -1 )
        dummy.next = node2 

        while node2 and node2.next :
            prev = node2.next 
            node2.next = node2.next.next 
            prev.next = dummy.next 
            dummy.next = prev

        # join both alternatively 

        newHead = ListNode( 0 )
        ans = newHead
        toggle = True  
        node2 = dummy.next

        while node1 and node2 :
            if toggle :
                newHead.next = node1
                node1 = node1.next 
            else :
                newHead.next = node2
                node2 = node2.next 

            newHead = newHead.next 
            newHead.next = None 
            toggle = not toggle

        newHead.next = node1 if node1 else node2

        head = ans.next 