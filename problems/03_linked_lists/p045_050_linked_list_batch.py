"""
Problems 45-50: Linked List — Remaining Set

45: Add Two Numbers             (#2)   Medium
46: Intersection of Two Lists   (#160) Easy
47: Palindrome Linked List      (#234) Easy
48: Swap Nodes in Pairs         (#24)  Medium
49: Rotate List                 (#61)  Medium
50: Flatten Multilevel DLL      (#430) Medium
"""

import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from list_node import ListNode, to_list, from_list
from typing import Optional


# ─── P45: Add Two Numbers ─────────────────────────────────────────────────────
def add_two_numbers(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    dummy = ListNode(0)
    cur = dummy
    carry = 0
    while l1 or l2 or carry:
        s = (l1.val if l1 else 0) + (l2.val if l2 else 0) + carry
        carry, digit = divmod(s, 10)
        cur.next = ListNode(digit)
        cur = cur.next
        l1 = l1.next if l1 else None
        l2 = l2.next if l2 else None
    return dummy.next


# ─── P46: Intersection of Two Lists ───────────────────────────────────────────
def get_intersection_node(headA: Optional[ListNode],
                           headB: Optional[ListNode]) -> Optional[ListNode]:
    """
    Two pointers: after reaching end, switch to other list's head.
    They'll meet at intersection (or both at None after same total steps).
    """
    a, b = headA, headB
    while a is not b:
        a = a.next if a else headB
        b = b.next if b else headA
    return a


# ─── P47: Palindrome Linked List ───────────────────────────────────────────────
def is_palindrome(head: Optional[ListNode]) -> bool:
    # Find middle
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    # Reverse second half
    prev, cur = None, slow
    while cur:
        nxt = cur.next; cur.next = prev; prev = cur; cur = nxt

    # Compare
    left, right = head, prev
    while right:
        if left.val != right.val:
            return False
        left = left.next; right = right.next
    return True


# ─── P48: Swap Nodes in Pairs ─────────────────────────────────────────────────
def swap_pairs(head: Optional[ListNode]) -> Optional[ListNode]:
    dummy = ListNode(0, head)
    prev = dummy
    while prev.next and prev.next.next:
        a, b = prev.next, prev.next.next
        a.next = b.next
        b.next = a
        prev.next = b
        prev = a
    return dummy.next


# ─── P49: Rotate List ─────────────────────────────────────────────────────────
def rotate_right(head: Optional[ListNode], k: int) -> Optional[ListNode]:
    if not head or not head.next or k == 0:
        return head
    # Find length and tail
    length, tail = 1, head
    while tail.next:
        length += 1; tail = tail.next
    k %= length
    if k == 0:
        return head
    # Find new tail
    new_tail = head
    for _ in range(length - k - 1):
        new_tail = new_tail.next
    new_head = new_tail.next
    new_tail.next = None
    tail.next = head
    return new_head


# ─── Tests ────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # P45
    r = add_two_numbers(from_list([2,4,3]), from_list([5,6,4]))
    assert to_list(r) == [7,0,8]   # 342 + 465 = 807

    # P47
    assert is_palindrome(from_list([1,2,2,1])) == True
    assert is_palindrome(from_list([1,2]))      == False

    # P48
    assert to_list(swap_pairs(from_list([1,2,3,4]))) == [2,1,4,3]

    # P49
    assert to_list(rotate_right(from_list([1,2,3,4,5]), 2)) == [4,5,1,2,3]
    print("✅ All tests passed!")
