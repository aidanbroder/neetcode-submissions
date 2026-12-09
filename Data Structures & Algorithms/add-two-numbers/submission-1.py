# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        curr_1 = l1
        curr_2 = l2
        mult = 1
        new_head = ListNode(0)
        curr = new_head
        total = 0

        while curr_1 or curr_2:
            if curr_1:
                total += curr_1.val * mult
                curr_1 = curr_1.next

            if curr_2:
                total += curr_2.val * mult
                curr_2 = curr_2.next

            mult *= 10
        
        total = str(total)
        curr = new_head

        for i in range(len(total)):
            if i == 0:
                new_head = ListNode(int(total[len(total) - 1 - i]))
                curr = new_head
            else:
                curr.next = ListNode(int(total[len(total) - 1 - i]))
                curr = curr.next
        
        return new_head


            