# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        curr = slow.next

        slow.next = None
        prev = None
# reverse list
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        l1 = head
        l2 = prev

        while l1 and l2:
            tmp1, tmp2 = l1.next, l2.next

            l1.next = l2
            l2.next = tmp1
            
            l2 = tmp2
            l1 = tmp1
        
