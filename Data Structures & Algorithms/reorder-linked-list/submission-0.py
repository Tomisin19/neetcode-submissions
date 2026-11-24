# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #find the middle point of the linked list
        fast = head
        slow = head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
        #split the linked list in half
        first = head
        second = slow.next
        slow.next = None
        temp = second
        pre = None
        #reverse the 2nd list
        while temp:
            nxt = temp.next
            temp.next = pre
            pre = temp
            temp = nxt
        #reorder the linked list
        curr1 = first
        curr2 = pre
        while curr1 and curr2:
            point1 = curr1.next
            point2 = curr2.next
            curr1.next = curr2
            curr2.next = point1
            curr1 = point1
            curr2 = point2

