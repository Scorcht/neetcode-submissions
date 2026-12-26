# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head.next
        #find middle
        while (fast and fast.next):
            slow = slow.next
            fast = fast.next.next
        
        mid = slow.next
        last = slow.next = None
        #reverse back half
        while (mid):
            temp = mid.next
            mid.next = last
            last = mid
            mid = temp
        front = head
        back = last
        #merge the two
        while (front and back):
            tempFront = front.next
            tempBack = back.next
            front.next = back
            back.next = tempFront
            front = tempFront
            back = tempBack
            