# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1:
            return list2
        if not list2:
            return list1
        head, prev = None, None
        while list1 and list2:
            nxt = None

            if list1.val < list2.val:
                nxt = list1
                list1 = list1.next
            else:
                nxt = list2
                list2 = list2.next
            
            if head is None:
                head = nxt
                prev = nxt
            else:
                prev.next = nxt
                prev = nxt
            
        if list1:
            prev.next = list1
        if list2:
            prev.next = list2
        
        return head

            