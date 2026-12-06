# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head.next == None:
            return
        # find the middle node
        slow = head
        fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        # reverse the latter half
        s = slow.next   # head of the latter half
        slow.next = None    # remove the edge from the last of the first half
        p = None
        slow = s

        while slow:
            c = slow.next
            slow.next = p
            p = slow
            slow = c
        
        # merge
        slow = p
        while slow: # the latter half is no shorter than the first half
            n = head.next
            head.next = slow
            s = slow.next
            slow.next = n
            slow = s
            head = n