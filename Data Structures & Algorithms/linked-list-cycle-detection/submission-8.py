# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        window = set()

        cur = head
        cur2 = head

        while cur and cur2.next is not None:
            
            cur = cur.next

            if cur2.next.next is None:
                break
            else:
                cur2 =cur2.next.next

            if cur and cur2 and cur.val == cur2.val:
                return True
        
        return False

        