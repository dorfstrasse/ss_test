# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution(object):
    def sortList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if head is None:
            return
        
        arr = []
        a = head
        b = head
        while a:
            arr.append(a.val)
            a = a.next
        
        arr = sorted(arr) # sorted
        for i in arr:
            b.val = i
            b =b.next
        return head