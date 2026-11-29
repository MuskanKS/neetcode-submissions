# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        mh = []

        for idx, head in enumerate(lists):
            if head is not None:
                heapq.heappush(mh, (head.val, idx, head))

        dummy = ListNode(0)
        curr = dummy

        while mh:
            value, idx, node = heapq.heappop(mh)
            curr.next = node
            curr = curr.next
            if node.next is not None:
                heapq.heappush(mh, (node.next.val, idx, node.next))

        return dummy.next