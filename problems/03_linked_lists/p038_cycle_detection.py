"""
Problem 38: Linked List Cycle Detection
Difficulty: Easy
Topic: Linked Lists, Floyd's Algorithm
LeetCode: #141

Problem Statement:
    Given head of a linked list, determine if there is a cycle in it.

Approach: Floyd's Tortoise & Hare
    - slow moves 1 step, fast moves 2 steps
    - If there's a cycle, they'll meet
    Time:  O(n)
    Space: O(1)
"""

import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from list_node import ListNode, from_list
from typing import Optional


def has_cycle(head: Optional[ListNode]) -> bool:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


# Bonus: Find cycle start node (LeetCode #142)
def detect_cycle(head: Optional[ListNode]) -> Optional[ListNode]:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            # Phase 2: find entry
            slow = head
            while slow is not fast:
                slow = slow.next
                fast = fast.next
            return slow
    return None


if __name__ == "__main__":
    # Build cycle: 3->2->0->-4->back to node at index 1
    nodes = [ListNode(3), ListNode(2), ListNode(0), ListNode(-4)]
    nodes[0].next = nodes[1]
    nodes[1].next = nodes[2]
    nodes[2].next = nodes[3]
    nodes[3].next = nodes[1]  # cycle back to index 1
    assert has_cycle(nodes[0]) == True
    assert detect_cycle(nodes[0]) is nodes[1]

    # No cycle
    no_cycle = from_list([1, 2, 3])
    assert has_cycle(no_cycle) == False
    assert detect_cycle(no_cycle) is None
    print("✅ All tests passed!")
