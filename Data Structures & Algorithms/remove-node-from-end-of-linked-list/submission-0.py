# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        temp = head
        pre = ListNode(0)
        pre.next = head
        curr = pre
        #seperate temp and pre by the length of n
        while n != 0:
            temp = temp.next
            n -=1
        #iterate pointers until temp reaches the end
        while temp:
            temp = temp.next
            pre = pre.next
        #remove the nth node
        pre.next = pre.next.next
        
        return curr.next
        