# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:

        slow = head
        fast = head

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        l1 = slow
        prev = None

        while l1:
            nxt = l1.next
            l1.next = prev
            prev = l1
            l1 = nxt
        

        left = head
        right = prev

        while right:
            
            if right.val != left.val:
                return False
            
            right = right.next
            left = left.next
        
        return True
        

            
        