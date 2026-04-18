"""
Problem 40: Remove Nth Node From End of List
Difficulty: Medium
Topic: Linked Lists, Two Pointers
LeetCode: #19

Problem Statement:
    Remove the nth node from end of the list. Return head.

Example:
    [1,2,3,4,5], n=2  →  [1,2,3,5]

Approach: Two pointers, 1-pass
    - Advance fast pointer n steps ahead
    - Move both until fast reaches end
    - slow.next is the node to remove
    Time:  O(L), Space: O(1)
"""

import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from list_node import ListNode, to_list, from_list
from typing import Optional


def remove_nth_from_end(head: Optional[ListNode], n: int) -> Optional[ListNode]:
    dummy = ListNode(0, head)
    fast = slow = dummy

    # Move fast n+1 steps ahead
    for _ in range(n + 1):
        fast = fast.next

    # Move both until fast is None
    while fast:
        slow = slow.next
        fast = fast.next

    slow.next = slow.next.next
    return dummy.next


if __name__ == "__main__":
    assert to_list(remove_nth_from_end(from_list([1,2,3,4,5]), 2)) == [1,2,3,5]
    assert to_list(remove_nth_from_end(from_list([1]), 1))          == []
    assert to_list(remove_nth_from_end(from_list([1,2]), 1))        == [1]
    print("✅ All tests passed!")
