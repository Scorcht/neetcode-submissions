# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head.next
        while (fast and fast.next):
            slow = slow.next
            fast = fast.next.next
        
        mid = slow.next
        prev = slow.next = None
        while mid:
            temp = mid.next
            mid.next = prev
            prev = mid
            mid = temp
        
        front = head
        back = prev
        while front and back:
            tempFront = front.next
            tempBack = back.next
            front.next = back
            back.next = tempFront
            front = tempFront
            back = tempBack