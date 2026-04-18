"""
Problem 36: Reverse Linked List
Difficulty: Easy
Topic: Linked Lists
LeetCode: #206

Problem Statement:
    Reverse a singly linked list. Return the new head.

Example:
    1->2->3->4->5  →  5->4->3->2->1

Approach A: Iterative (3 pointers)
    Time:  O(n), Space: O(1)

Approach B: Recursive
    Time:  O(n), Space: O(n) — call stack
"""

import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from list_node import ListNode, to_list, from_list
from typing import Optional


# Iterative
def reverse_list(head: Optional[ListNode]) -> Optional[ListNode]:
    prev = None
    cur = head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


# Recursive
def reverse_list_recursive(head: Optional[ListNode]) -> Optional[ListNode]:
    if not head or not head.next:
        return head
    new_head = reverse_list_recursive(head.next)
    head.next.next = head
    head.next = None
    return new_head


if __name__ == "__main__":
    assert to_list(reverse_list(from_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(reverse_list(from_list([1, 2])))           == [2, 1]
    assert to_list(reverse_list(from_list([])))               == []
    assert to_list(reverse_list_recursive(from_list([1, 2, 3]))) == [3, 2, 1]
    print("✅ All tests passed!")
