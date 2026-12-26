# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        curr = head
        while (curr):
            length += 1
            curr = curr.next
        
        target = length - n
        if (target == 0):
            return head.next
        count = 1
        track = head
        while (count < target):
            track = track.next
            count += 1
        track.next = track.next.next
        return head

        
            
            

            

        