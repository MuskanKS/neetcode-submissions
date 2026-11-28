# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
            

        newHead = slow.next 
        slow.next = None
        curr = newHead
        prev = None

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        newHead = prev
        currHead = head
    


        while newHead is not None:
            newHead_next = newHead.next
            currHead_next = currHead.next

            currHead.next = newHead
            newHead.next =  currHead_next

            currHead = currHead_next
            newHead = newHead_next