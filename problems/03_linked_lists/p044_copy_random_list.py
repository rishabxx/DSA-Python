"""
Problem 44: Copy List with Random Pointer
Difficulty: Medium
Topic: Linked Lists, HashMap
LeetCode: #138

Problem Statement:
    A linked list where each node has a next and random pointer
    (random may point to any node or None). Make a deep copy.

Example:
    [[7,null],[13,0],[11,4],[10,2],[1,0]]
    → same structure, new nodes

Approach: HashMap old_node → new_node
    Pass 1: Create all clones
    Pass 2: Wire next and random pointers
    Time:  O(n), Space: O(n)
"""

from typing import Optional


class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = x
        self.next = next
        self.random = random


def copy_random_list(head: Optional[Node]) -> Optional[Node]:
    if not head:
        return None

    old_to_new = {}

    # Pass 1: Create clones
    cur = head
    while cur:
        old_to_new[cur] = Node(cur.val)
        cur = cur.next

    # Pass 2: Wire pointers
    cur = head
    while cur:
        if cur.next:
            old_to_new[cur].next   = old_to_new[cur.next]
        if cur.random:
            old_to_new[cur].random = old_to_new[cur.random]
        cur = cur.next

    return old_to_new[head]


if __name__ == "__main__":
    # Build: [[7,null],[13,0],[11,4]]
    n1 = Node(7)
    n2 = Node(13)
    n3 = Node(11)
    n1.next = n2; n2.next = n3
    n2.random = n1
    n3.random = n1
    clone = copy_random_list(n1)
    assert clone is not n1
    assert clone.val == 7
    assert clone.next.random is clone   # 13's random points to clone of 7
    print("✅ All tests passed!")
