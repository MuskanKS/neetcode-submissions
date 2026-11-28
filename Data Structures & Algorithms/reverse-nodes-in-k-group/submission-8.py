# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0)
        grp_prev = dummy
        dummy.next = head

        while True:
            kth = grp_prev
            for _ in range(k):
                kth = kth.next
                if kth is None:
                    return dummy.next

            grp_nxt = kth.next
            prev = grp_nxt
            curr = grp_prev.next

            while curr is not grp_nxt:
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp

            old_grp_head = grp_prev.next
            grp_prev.next = kth
            grp_prev = old_grp_head
