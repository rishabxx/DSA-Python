"""
Problem 43: Merge K Sorted Lists
Difficulty: Hard
Topic: Linked Lists, Heap / Divide & Conquer
LeetCode: #23

Problem Statement:
    Merge k sorted linked lists and return one sorted list.

Approach A: Min-Heap (Priority Queue)
    - Push (val, list_index, node) for each list head
    - Pop min, push its next
    Time:  O(N log k)  N = total nodes, k = num lists
    Space: O(k)

Approach B: Divide & Conquer — pairwise merge
    Time:  O(N log k)
"""

import heapq
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from list_node import ListNode, to_list, from_list
from typing import Optional


def merge_k_lists(lists: list[Optional[ListNode]]) -> Optional[ListNode]:
    heap = []
    # (value, tie_breaker, node)  — tie_breaker avoids comparing ListNodes
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))

    dummy = ListNode(0)
    cur = dummy

    while heap:
        val, i, node = heapq.heappop(heap)
        cur.next = node
        cur = cur.next
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))

    return dummy.next


if __name__ == "__main__":
    lists = [from_list([1,4,5]), from_list([1,3,4]), from_list([2,6])]
    assert to_list(merge_k_lists(lists)) == [1,1,2,3,4,4,5,6]

    assert to_list(merge_k_lists([])) == []
    assert to_list(merge_k_lists([from_list([])])) == []
    print("✅ All tests passed!")
