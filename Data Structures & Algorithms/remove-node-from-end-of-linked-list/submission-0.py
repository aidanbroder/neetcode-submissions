# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        # calculate length
        length = 0
        curr = head
        while curr:
            curr = curr.next
            length += 1

        pos = length - n

        target = head
        prev = None
        for i in range(pos):
            prev = target
            target = target.next
        
        if target.next:
            if prev:
                prev.next = target.next
            else:
                head = target.next
        else:
            if prev:
                prev.next = None
            else:
                head = None
    
        return head