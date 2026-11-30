'''You are given two linked lists: list1 and list2 of sizes n and m respectively.

Remove list1's nodes from the ath node to the bth node, and put list2 in their place.

Build the result list and return its head.

 

Example 1:


Input: list1 = [10,1,13,6,9,5], a = 3, b = 4, list2 = [1000000,1000001,1000002]
Output: [10,1,13,1000000,1000001,1000002,5]
Explanation: We remove the nodes 3 and 4 and put the entire list2 in their place. The blue edges and nodes in the above figure indicate the result.'''

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def mergeInBetween(self, list1: ListNode, a: int, b: int, list2: ListNode) -> ListNode:
        temp2=list2
        while temp2.next is not None:
            temp2=temp2.next
        count=0
        curr=list1
        temp=list1
        while count<b:
            if count+1<a:
                curr=curr.next
                temp=temp.next
            elif count+1==a:
                curr=curr.next
                temp.next=list2
            else:
                curr=curr.next
            count+=1
        temp2.next=curr.next
        return list1