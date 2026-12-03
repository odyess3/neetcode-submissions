# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        dummy = ListNode()
        merge = dummy


        l1 = list1
        l2 = list2

        while l1 and l2:

            if l1.val < l2.val:
                merge.next = l1
                l1 = l1.next
            
            else:
                merge.next = l2
                l2 = l2.next
            
            merge = merge.next
        

        if l1:
            while l1:
                merge.next = l1
                merge = merge.next
                l1 = l1.next
        
        else:
            while l2:
                merge.next = l2
                merge = merge.next
                l2 = l2.next
        
        return dummy.next

        