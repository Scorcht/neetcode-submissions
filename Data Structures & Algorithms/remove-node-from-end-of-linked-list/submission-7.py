# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        curr = head
        while curr:
            curr = curr.next
            length += 1
        
        curr = head
        target = length - n
        if target == 0:
            return head.next
        for i in range(target):
            if (i + 1 == target):
                curr.next = curr.next.next
                break
            curr = curr.next
        return head
