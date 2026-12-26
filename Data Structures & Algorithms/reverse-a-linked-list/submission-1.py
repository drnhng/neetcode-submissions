# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        b4 = None
        p1 = head
        while p1:
            tmp = p1.next
            p1.next = b4
            b4 = p1
            p1 = tmp
        return b4