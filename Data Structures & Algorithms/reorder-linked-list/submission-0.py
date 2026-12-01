# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        stack = []
        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        if fast:
            slow = slow.next
        while slow:
            stack.append(slow)
            slow = slow.next
        
        prev = head
        while stack:
            node = stack.pop()

            tmp = prev.next
            prev.next = node
            node.next = tmp

            prev = tmp
        
        prev.next = None
