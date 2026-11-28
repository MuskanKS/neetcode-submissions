# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr = head
        length = 0

        while curr is not None:
            curr = curr.next
            length += 1

        steps = length - n
        dummy = ListNode(0)
        # empty list node mat rakhna beta 
        dummy.next = head
        slow = dummy

        for _ in range(steps):
            slow = slow.next

        slow.next = slow.next.next

        return dummy.next
        