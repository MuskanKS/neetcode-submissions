# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        curr = dummy

        while list1 is not None and list2 is not None:
            l1 = list1.val
            l2 = list2.val

            if l1 <= l2:
                curr.next = ListNode(l1)
                list1 = list1.next
            else:
                curr.next = ListNode(l2)
                list2 = list2.next

            curr = curr.next

        
        curr.next = list1 if list1 is not None else list2

        return dummy.next