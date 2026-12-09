# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        p1 = list1
        p2 = list2
        dummy = ListNode()
        tail = dummy

        while p1 or p2:
            if not p2 or (p1 and p1.val <= p2.val):
                tail.next = p1
                tail = tail.next
                p1 = p1.next
            else:
                tail.next = p2
                tail = tail.next
                p2 = p2.next
        
        return dummy.next
        