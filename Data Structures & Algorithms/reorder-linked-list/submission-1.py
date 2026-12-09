# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # find length of list

        length = 0
        curr = head
        while curr:
            length += 1
            curr = curr.next
        
        # separate first half and second half
        mid = head
        for i in range((length // 2) - 1):
            mid = mid.next
        
        first = head
        curr = mid.next
        mid.next = None
        prev = None

        # reverse second half of list
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        
        second = prev
        
        for i in range((length // 2)):
            first_nxt = first.next
            second_nxt = second.next

            first.next = second
            if first_nxt:
                second.next = first_nxt

            first = first_nxt
            second = second_nxt
        




