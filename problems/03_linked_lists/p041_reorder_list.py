"""
Problem 41: Reorder List
Difficulty: Medium
Topic: Linked Lists
LeetCode: #143

Problem Statement:
    Given list L0→L1→…→Ln-1→Ln,
    reorder it to: L0→Ln→L1→Ln-1→L2→Ln-2→…
    Do it in-place.

Example:
    [1,2,3,4]   →  [1,4,2,3]
    [1,2,3,4,5] →  [1,5,2,4,3]

Approach: 3 steps
    1. Find middle (slow/fast pointers)
    2. Reverse second half
    3. Merge two halves alternately
    Time:  O(n), Space: O(1)
"""

import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from list_node import ListNode, to_list, from_list
from typing import Optional


def reorder_list(head: Optional[ListNode]) -> None:
    if not head or not head.next:
        return

    # Step 1: Find middle
    slow, fast = head, head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next

    # Step 2: Reverse second half
    prev, cur = None, slow.next
    slow.next = None  # Cut the list
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    second = prev  # Head of reversed second half

    # Step 3: Merge
    first = head
    while second:
        tmp1, tmp2 = first.next, second.next
        first.next = second
        second.next = tmp1
        first = tmp1
        second = tmp2


if __name__ == "__main__":
    h = from_list([1,2,3,4]); reorder_list(h)
    assert to_list(h) == [1,4,2,3]

    h2 = from_list([1,2,3,4,5]); reorder_list(h2)
    assert to_list(h2) == [1,5,2,4,3]
    print("✅ All tests passed!")
