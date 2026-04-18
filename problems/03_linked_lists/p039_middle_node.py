"""
Problem 39: Find Middle of Linked List
Difficulty: Easy
Topic: Linked Lists, Two Pointers
LeetCode: #876

Problem Statement:
    Return the middle node of a linked list.
    If two middle nodes exist, return the second middle.

Example:
    1->2->3->4->5       → node 3
    1->2->3->4->5->6    → node 4

Approach: Slow + Fast pointer
    When fast reaches end, slow is at middle.
    Time:  O(n), Space: O(1)
"""

import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from list_node import ListNode, to_list, from_list
from typing import Optional


def middle_node(head: Optional[ListNode]) -> Optional[ListNode]:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


if __name__ == "__main__":
    assert to_list(middle_node(from_list([1,2,3,4,5])))   == [3,4,5]
    assert to_list(middle_node(from_list([1,2,3,4,5,6]))) == [4,5,6]
    assert to_list(middle_node(from_list([1])))            == [1]
    print("✅ All tests passed!")
