# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        last = None
        while (curr and curr.next != None):
            temp = curr.next
            curr.next = last
            last = curr
            curr = temp
        if (curr):
            curr.next = last
        return curr