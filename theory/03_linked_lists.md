# 🔗 Linked Lists — Complete Theory Guide

---

## 1. What is a Linked List?

A Linked List is a sequence of **nodes**, each containing a VALUE and a **pointer (reference)
to the next node**. Unlike arrays, nodes are **scattered in memory** — there's no
guarantee of contiguous storage.

```
Singly Linked List (each node points FORWARD only):
  head
   │
   ▼
 ┌─────┬────┐   ┌─────┬────┐   ┌─────┬────┐   ┌─────┬──────┐
 │  1  │ ●──┼──▶│  2  │ ●──┼──▶│  3  │ ●──┼──▶│  4  │ None │
 └─────┴────┘   └─────┴────┘   └─────┴────┘   └─────┴──────┘
  node0           node1           node2           node3 (tail)

Doubly Linked List (each node has prev AND next):
  None ←──┬─────┬────┬──▶ ←──┬─────┬────┬──▶ ←──┬─────┬────┬──▶ None
           │  1  │ ●  │       │  2  │ ●  │       │  3  │ ●  │
           └─────┴────┘       └─────┴────┘       └─────┴────┘
           prev=None          prev=node0          prev=node1

WHY LINKED LISTS?
  Array:       O(1) access, O(n) insert/delete
  Linked List: O(n) access, O(1) insert/delete AT A KNOWN POSITION
  → Use when you need constant-time insertions/deletions at known positions.

In Python (no pointers), we simulate with a class:
```

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val  = val
        self.next = next    # reference to next ListNode

# Create: 1 → 2 → 3 → None
node3 = ListNode(3)
node2 = ListNode(2, node3)
node1 = ListNode(1, node2)
head = node1   # head points to first node
```

---

## 2. Complexity Reference

| Operation          | Singly LL    | Doubly LL    | Array      |
|--------------------|-------------|-------------|------------|
| Access by index    | O(n)        | O(n)        | **O(1)**   |
| Search for value   | O(n)        | O(n)        | O(n)       |
| Insert at head     | **O(1)**    | **O(1)**    | O(n)       |
| Insert at tail*    | **O(1)**\*  | **O(1)**\*  | O(1)       |
| Insert in middle   | O(n)+O(1)† | O(n)+O(1)† | O(n)       |
| Delete at head     | **O(1)**    | **O(1)**    | O(n)       |
| Delete at known pos| **O(1)**†   | **O(1)**    | O(n)       |

\* If tail pointer is maintained (common in interview problems)
† "Middle insert/delete" — O(n) to FIND the position, O(1) to do the operation

---

## 3. Core Patterns (Deep Dives)

### 3.1 In-Place Reversal — The Three-Pointer Trick
*"Save next before you break the link, then repoint, then advance"*

```
Input:  1 → 2 → 3 → 4 → None

We need THREE pointers because reversing curr.next loses the only
reference to the REST of the list:

prev=None   curr=1   (we start here)

Step 1: Save: nxt = curr.next = 2   (or we'll lose the rest!)
        Reverse: curr.next = prev = None   (1 now points back)
        Advance: prev = curr = 1,  curr = nxt = 2

State:  None ← 1    2 → 3 → 4 → None
                     ↑ curr

Step 2: nxt = 3
        curr.next = prev = 1   (2 points back to 1)
        prev = 2,  curr = 3

State:  None ← 1 ← 2    3 → 4 → None

Step 3: nxt = 4
        curr.next = prev = 2
        prev = 3,  curr = 4

State:  None ← 1 ← 2 ← 3    4 → None

Step 4: nxt = None
        curr.next = prev = 3
        prev = 4,  curr = None

State:  None ← 1 ← 2 ← 3 ← 4    curr=None

Loop ends (curr is None).
New head = prev = 4  ✓

Output: 4 → 3 → 2 → 1 → None  ✓
```

```python
def reverse_list(head: ListNode) -> ListNode:
    prev, curr = None, head

    while curr:
        nxt = curr.next    # SAVE: don't lose the rest of the list!
        curr.next = prev   # REVERSE: repoint this node backward
        prev = curr        # ADVANCE: prev slides forward
        curr = nxt         # ADVANCE: curr slides forward

    return prev            # prev is the new head (last non-None node we processed)
```

---

### 3.2 Fast & Slow Pointers (Floyd's Tortoise & Hare)
*"Slow moves 1 step per round; fast moves 2 steps. Their behavior reveals structure."*

```
Application 1: Cycle Detection
  1 → 2 → 3 → 4 → 5
               ↑       ↓
               7 ← 6 ←─┘   (cycle: 4→5→6→7→4→...)

  slow and fast start at head.
  Each round: slow += 1,  fast += 2.

  Round 1: slow=2, fast=3
  Round 2: slow=3, fast=5
  Round 3: slow=4, fast=7
  Round 4: slow=5, fast=5  ← THEY MET! → cycle exists ✓

  WHY THEY ALWAYS MEET:
  Fast gains on slow by 1 step per round (relative velocity = 1).
  Once both are in the cycle, fast will catch up → meet exactly.
  If no cycle: fast hits None first → no cycle.

Application 2: Find Middle of List
  1 → 2 → 3 → 4 → 5   (odd length)
  Rounds:
    1: slow=2, fast=3
    2: slow=3, fast=5
    3: fast.next=None → stop. slow=3 = MIDDLE  ✓

  1 → 2 → 3 → 4   (even length)
  Rounds:
    1: slow=2, fast=3
    2: slow=3, fast=None‽ → fast.next=None → stop. slow=3=second middle.
    (or while fast and fast.next: gives first middle = 2)
```

```python
# Cycle detection
def has_cycle(head: ListNode) -> bool:
    slow = fast = head
    while fast and fast.next:    # fast needs 2 steps, check both
        slow = slow.next
        fast = fast.next.next
        if slow == fast:         # pointers meet → cycle!
            return True
    return False                 # fast reached None → no cycle

# Find middle (first middle for even-length lists)
def find_middle(head: ListNode) -> ListNode:
    slow = fast = head
    while fast and fast.next:    # stop when fast can't take 2 steps
        slow = slow.next
        fast = fast.next.next
    return slow                  # slow is at the middle
```

---

### 3.3 Find Cycle Start (Floyd's Phase 2)
*"After detecting a cycle, reset slow to head. Advance both by 1 step until they meet — that's the cycle start."*

```
Mathematical proof (why this works):
  Let F = distance from head to cycle start
  Let C = cycle circumference
  Let D = distance from cycle start to meeting point

  When slow and fast meet inside the cycle:
    slow traveled: F + D
    fast traveled: F + D + k×C  (fast went around the cycle k more times)

  fast = 2 × slow:
    F + D + k×C = 2(F + D)
    k×C = F + D
    F = k×C - D

  Now: reset slow to head. Advance both by 1 step.
    After F more steps: slow is at cycle start (traveled F from head).
    After F more steps: fast was at meeting point, traveled F more steps
      = D + F = D + (k×C - D) = k×C steps WITHIN the cycle
      = k full cycles → fast is back at cycle start!
  They meet at cycle start. ✓

Visualization:
  head=1 → 2 → 3 → 4 ← (cycle start)
                    ↑         ↓
                    7 ← 6 ← 5

  Meeting point = node 6 (or wherever)
  Reset slow to head=1. Both advance 1 at a time.
  They'll converge at node 4 = cycle start.
```

```python
def detect_cycle(head: ListNode) -> ListNode | None:
    slow = fast = head

    # Phase 1: Detect if cycle exists (find meeting point)
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            break
    else:
        return None    # no cycle

    # Phase 2: Find cycle start
    slow = head        # reset slow to head
    while slow != fast:
        slow = slow.next    # both move 1 step
        fast = fast.next    # (fast is still inside the cycle)

    return slow   # they meet at the cycle's starting node
```

---

### 3.4 Remove Nth Node from End
*"Create a gap of n between two pointers. When fast hits None, slow.next is the target."*

```
List: 1 → 2 → 3 → 4 → 5    n=2 (remove 2nd from end = node 4)

Use a DUMMY head to handle the edge case of removing the head itself.
dummy → 1 → 2 → 3 → 4 → 5
 ↑ slow

Step 1: Advance fast by n+1 steps (slow stays at dummy):
  fast moves to node 3 (index n+1=3 from start of dummy...1,2,3)

Step 2: Advance both until fast is None:
  Iteration 1: slow=1, fast=4
  Iteration 2: slow=2, fast=5
  Iteration 3: slow=3, fast=None → stop!

  Now slow is at node 3 (one BEFORE the target node 4).
  slow.next = node 4  → the node to REMOVE.

Step 3: slow.next = slow.next.next → remove node 4.

Result: 1 → 2 → 3 → 5 → None  ✓

WHY n+1 (not n)?
  We want slow one BEFORE the target so slow.next = target.
  gap of n+1 means when fast=None, slow is n+1 behind last node
  = position n from end - 1 = one before the target.
```

```python
def remove_nth_from_end(head: ListNode, n: int) -> ListNode:
    dummy = ListNode(0, head)    # dummy node handles head-deletion edge case
    slow, fast = dummy, dummy

    # Advance fast n+1 steps ahead of slow
    for _ in range(n + 1):
        fast = fast.next

    # Advance both until fast is None
    while fast:
        slow = slow.next
        fast = fast.next

    # slow.next is the node to remove
    slow.next = slow.next.next

    return dummy.next    # return head (may have changed if we deleted head)
```

---

### 3.5 Reorder List
*"Split at mid, reverse second half, then merge alternately"*

```
Input: 1 → 2 → 3 → 4 → 5
Output: 1 → 5 → 2 → 4 → 3

Step 1: Find middle via slow/fast pointers.
  middle = 3

Step 2: Split → First half: 1→2→3, Second half: 4→5

Step 3: Reverse second half: 5→4

Step 4: Merge alternately:
  Take from first: 1. Take from second: 5.
  1 → 5 → remaining_first(2→3), remaining_second(4)
  Take 2. Take 4.
  1 → 5 → 2 → 4 → remaining_first(3), second empty.
  Append 3.
  1 → 5 → 2 → 4 → 3  ✓
```

```python
def reorder_list(head: ListNode) -> None:
    if not head or not head.next:
        return

    # Step 1: Find middle (slow/fast)
    slow, fast = head, head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    # slow is now at the middle

    # Step 2: Reverse second half (from slow.next onward)
    prev, curr = None, slow.next
    slow.next = None    # disconnect first and second halves
    while curr:
        nxt = curr.next
        curr.next = prev
        prev, curr = curr, nxt
    second = prev    # head of reversed second half

    # Step 3: Merge alternately
    first = head
    while second:
        tmp1, tmp2 = first.next, second.next
        first.next = second    # interleave
        second.next = tmp1
        first, second = tmp1, tmp2
```

---

### 3.6 LRU Cache (HashMap + Doubly Linked List)
*"O(1) get AND O(1) put — the most-recently-used node is always one step away"*

```
The fundamental challenge: we need both:
  1. O(1) lookup by key → HashMap (key → node)
  2. O(1) "move to most-recent" → Doubly Linked List (can delete any node
     in O(1) given a pointer to it, unlike singly linked list)

Structure (DLL between sentinel nodes):
  HEAD_SENTINEL ↔ [k3, LRU] ↔ [k1] ↔ [k2, MRU] ↔ TAIL_SENTINEL
                    ↑                        ↑
                  evict                   most recent

  Evict: remove node adjacent to HEAD_SENTINEL (LRU)
  Access/Insert: move/add node adjacent to TAIL_SENTINEL (MRU)

Example with capacity=2:
  put(1,1): map={1:[1]}, DLL=[NODE_1]
  put(2,2): map={1,2},   DLL=[NODE_1, NODE_2]   (2 is MRU)
  get(1):   move 1 to MRU, map=same, DLL=[NODE_2, NODE_1]
  put(3,3): capacity exceeded! evict LRU=NODE_2.
            map={1,3}, DLL=[NODE_1, NODE_3]
  get(2):   return -1 (evicted)
```

```python
class LRUCache:
    class Node:
        def __init__(self, key=0, val=0):
            self.key = key
            self.val = val
            self.prev = self.next = None   # doubly linked

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}    # key → Node

        # Sentinel nodes: head=LRU side, tail=MRU side
        self.head = self.Node()
        self.tail = self.Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node: 'LRUCache.Node') -> None:
        """Remove a node from the DLL (O(1) with prev/next pointers)."""
        node.prev.next = node.next
        node.next.prev = node.prev

    def _insert_mru(self, node: 'LRUCache.Node') -> None:
        """Insert node just before tail (= most-recently-used position)."""
        node.prev = self.tail.prev
        node.next = self.tail
        self.tail.prev.next = node
        self.tail.prev = node

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self._remove(node)       # remove from current position
        self._insert_mru(node)   # move to MRU position
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self._remove(self.cache[key])   # remove old entry
        node = self.LRUCache.Node(key, value) if False else self.Node(key, value)
        self._insert_mru(node)
        self.cache[key] = node

        if len(self.cache) > self.capacity:
            # Evict LRU: node just after head sentinel
            lru = self.head.next
            self._remove(lru)
            del self.cache[lru.key]
```

---

## 4. The Dummy Node Pattern

*"Always use a sentinel dummy head when the actual head might change during processing."*

```python
# Without dummy: must special-case head deletion
if head.val == target:
    head = head.next
    ...

# With dummy: head deletion handled uniformly
dummy = ListNode(0)
dummy.next = head
curr = dummy
while curr.next:
    if curr.next.val == target:
        curr.next = curr.next.next   # skip over target node
    else:
        curr = curr.next
return dummy.next   # real head (might have changed but dummy.next handles it)
```

---

## 5. Pattern Recognition Guide

| Problem says...                         | Think...                               |
|-----------------------------------------|----------------------------------------|
| Reverse a linked list                   | 3-pointer: prev, curr, nxt             |
| Find middle of list                     | Slow/Fast (2:1 speed)                  |
| Detect if cycle exists                  | Floyd's — fast catches slow in cycle   |
| Find WHERE cycle starts                 | Floyd's Phase 2: reset slow, both@1    |
| Remove nth node from end                | Two pointers, gap = n+1                |
| Palindrome linked list                  | Find mid → reverse half → compare      |
| Merge two sorted lists                  | Dummy head + compare front elements    |
| Merge K sorted lists                    | Min-heap keyed by node value           |
| Deep copy with random pointers          | HashMap (old node → new node)          |
| O(1) cache get/put with eviction        | HashMap + Doubly Linked List (LRU)     |
| Head deletion might happen              | Use a dummy sentinel head node         |

---

## 6. Common Mistakes

```python
# Mistake 1: Forgetting to save nxt before reversing
curr.next = prev        # WRONG: prev now has no way back to the rest!
nxt = curr.next         # CORRECT: save BEFORE reversing
curr.next = prev

# Mistake 2: fast and fast.next in fast-slow check
while fast:             # WRONG: fast.next.next errors if fast.next is None
while fast and fast.next:  # CORRECT: both must be valid before taking 2 steps

# Mistake 3: Missing n+1 offset in remove-nth-from-end
for _ in range(n):          # WRONG: slow ends up AT target, not before it
for _ in range(n + 1):      # CORRECT: slow ends up one BEFORE target

# Mistake 4: Not disconnecting halves in reorder→ infinite loop
slow.next = None   # ← MUST break the connection between first and second half!
```

---

## 7. Must-Know Problems (Linked Lists)

| #   | Problem                            | Pattern                         | Difficulty |
|-----|------------------------------------|---------------------------------|-----------|
| 36  | Reverse Linked List                | 3-pointer iterative             | Easy      |
| 37  | Reverse Linked List II (range)     | 3-pointer with boundary nodes   | Medium    |
| 38  | Linked List Cycle I (detect)       | Floyd's fast/slow               | Easy      |
| 39  | Linked List Cycle II (find start)  | Floyd's Phase 2                 | Medium    |
| 40  | Remove Nth From End                | Two pointers gap n+1            | Medium    |
| 41  | Reorder List                       | Find mid + reverse + merge      | Medium    |
| 42  | LRU Cache                          | HashMap + DLL                   | Medium    |
| 43  | Merge K Sorted Lists               | Min-heap by node value          | Hard      |
| 44  | Copy List with Random Pointer      | HashMap (old→new node)          | Medium    |
| 45  | Sort List (merge sort)             | Find mid + merge                | Medium    |
| 46  | Palindrome Linked List             | Find mid + reverse + compare    | Easy      |
