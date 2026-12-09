"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        new_head = Node(head.val, None) if head else None
        if not new_head:
            return new_head
        
        node_map = {head: new_head} # original: new
        
        curr = head.next
        new_curr = new_head

        while curr:
            new_curr.next = Node(curr.val, None)
            new_curr = new_curr.next
            node_map[curr] = new_curr
            curr = curr.next

        new_curr = new_head
        curr = head
        while curr:
            new_curr.random = node_map[curr.random] if curr.random else None
            curr = curr.next
            new_curr = new_curr.next

        return new_head