# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:

        cur = head
        list1 = []

        while cur:
            list1.append(cur.val)
            cur = cur.next
        
        l=0
        r = len(list1)-1

        while l <= r:
            if list1[l] != list1[r]:
                return False
            
            l+=1
            r-=1
            
        
        return True
        