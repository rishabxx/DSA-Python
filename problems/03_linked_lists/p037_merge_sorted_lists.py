"""
Problem 37: Merge Two Sorted Lists
Difficulty: Easy
Topic: Linked Lists
LeetCode: #21

Problem Statement:
    Merge two sorted linked lists and return one sorted list.

Example:
    1->2->4  &  1->3->4  →  1->1->2->3->4->4

Approach: Dummy head + pointer walking
    Time:  O(m+n)
    Space: O(1)
"""

import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from list_node import ListNode, to_list, from_list
from typing import Optional


def merge_two_lists(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    dummy = ListNode(0)
    cur = dummy

    while l1 and l2:
        if l1.val <= l2.val:
            cur.next = l1
            l1 = l1.next
        else:
            cur.next = l2
            l2 = l2.next
        cur = cur.next

    cur.next = l1 or l2
    return dummy.next


if __name__ == "__main__":
    r = merge_two_lists(from_list([1,2,4]), from_list([1,3,4]))
    assert to_list(r) == [1,1,2,3,4,4]

    r2 = merge_two_lists(from_list([]), from_list([]))
    assert to_list(r2) == []

    r3 = merge_two_lists(from_list([]), from_list([0]))
    assert to_list(r3) == [0]
    print("✅ All tests passed!")
