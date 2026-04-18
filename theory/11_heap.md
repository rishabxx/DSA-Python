# 🏔️ Heap (Priority Queue) — Complete Theory Guide

---

## 1. What is a Heap?

A heap is a **complete binary tree** (all levels fully filled except possibly the last,
which is filled left to right) that satisfies the **heap property**:

```
MAX-HEAP property: every parent ≥ its children → ROOT = MAX ELEMENT
  Max-Heap example:
          [10]
         /    \
       [7]    [9]
      / \    /
    [4] [5] [8]
  Parent 10 ≥ children 7,9 ✓    Parent 7 ≥ children 4,5 ✓    etc.

MIN-HEAP property: every parent ≤ its children → ROOT = MIN ELEMENT
  Min-Heap example:
          [1]
         /   \
       [3]   [2]
      / \
    [6] [4]

Python's heapq module implements a MIN-HEAP.
For max-heap in Python: negate values → push -x, pop gives -(−x) = x.
```

---

## 2. Heap as an Array (No Pointers Needed!)

*"A complete binary tree can be stored compactly as an array using index arithmetic."*

```
Tree level-order traversal:
         [0]
        /   \
      [1]   [2]
     / \    /
   [3] [4] [5]

Array index:  0    1    2    3    4    5
Array values:[10,  7,   9,   4,   5,   8]  (for this max-heap)

Index arithmetic:
  Parent of node i:      (i - 1) // 2
  Left child of node i:  2*i + 1
  Right child of node i: 2*i + 2

Verify: node at index 1 (value 7)
  Parent: (1-1)//2 = 0 ✓ (value 10)
  Left:   2*1+1   = 3 ✓ (value 4)
  Right:  2*1+2   = 4 ✓ (value 5)

WHY array representation?
  - No pointer overhead (each node doesn't store child addresses)
  - Cache-friendly: consecutive memory access during heap traversal
  - Simple index math replaces tree navigation
```

---

## 3. Core Operations (Visual)

### Push — Sift Up (Bubble Up)

*"Add to end of array; swap upward with parent while heap property violated."*

```
Add 12 to max-heap [10, 7, 9, 4, 5]:

Step 1: Append to end:
  Array: [10, 7, 9, 4, 5, 12]

  Tree:        [10]
              /    \
            [7]    [9]
           / \    /
         [4] [5] [12]

Step 2: Sift up — 12 > parent 9 → swap:
  Array: [10, 7, 12, 4, 5, 9]

  Tree:        [10]
              /    \
            [7]    [12]
           / \    /
         [4] [5] [9]

Step 3: 12 > parent 10 → swap:
  Array: [12, 7, 10, 4, 5, 9]

  Tree:        [12]       ← new max at root!
              /    \
            [7]    [10]
           / \    /
         [4] [5] [9]

Done! O(log n) — at most height = log n swaps
```

### Pop — Sift Down (Heapify Down)

*"Swap root with last element; remove last; sift root down to restore order."*

```
Pop max (12) from [12, 7, 10, 4, 5, 9]:

Step 1: Swap root with last → [9, 7, 10, 4, 5, 12]
Step 2: Remove last → [9, 7, 10, 4, 5]
Step 3: Sift 9 down:
  9's children: left=7 (idx 1), right=10 (idx 2)
  Max child = 10. 10 > 9 → swap(9, 10)

  Array: [10, 7, 9, 4, 5]

  Tree:        [10]
              /    \
            [7]    [9]
           / \
         [4] [5]

  9's children: none (idx 2 has no children in size-5 array)
  Done! Heap property restored.  O(log n)

WHY swap with last and sift down (not just remove root)?
  Removing root leaves a hole. We must fill it without breaking the
  complete-tree property. Last element is safe to move: it fills the hole,
  then we just restore the heap order by sifting down.
```

### Heapify — Build from Arbitrary Array

```
heapify converts [3,1,4,1,5,9,2,6] into a heap in O(n) — not n × O(log n)!

Start from the last INTERNAL node (index (n-1)//2) and sift down to index 0.
Each sift down is O(log n), but most nodes are near the bottom → very few swaps
→ amortized analysis gives O(n) total.

heapq.heapify([3,1,4,1,5,9,2,6])  → in-place min-heap in O(n)!
```

---

## 4. Core Patterns (Deep Dives)

### 4.1 Kth Largest Element

```
Find 2nd largest in [1, 1, 1, 2, 2, 3]:

APPROACH 1: Sort descending, return index k-1.  O(n log n)

APPROACH 2: Min-heap of size k (keep k largest, evict the smallest):
  heap always has "the k largest elements seen so far"

  Push 1: heap=[1]       (size=1 ≤ k=2)
  Push 1: heap=[1,1]     (size=2 = k)
  Push 1: size>k → pop min(1), push 1: heap=[1,1]  (still smallest is 1)
  Push 2: size=k; heap min=1 < 2? → pop 1, push 2: heap=[1,2]
  Push 2: heap min=1 < 2? → pop 1, push 2: heap=[2,2]
  Push 3: heap min=2 < 3? → pop 2, push 3: heap=[2,3]

  heap[0] = 2 = kth largest  ✓

  WHY min-heap of size k?
    The root is the SMALLEST of the k largest → that's the kth largest!
    Time: O(n log k). Space: O(k).
    Better than sorting when k << n.

BEST APPROACH: QuickSelect O(n) average (see Sorting chapter).
```

```python
import heapq
from collections import Counter

def top_k_frequent(nums: list[int], k: int) -> list[int]:
    freq = Counter(nums)    # O(n) frequency count

    # Option A: Use a min-heap of size k (evict least frequent)
    # Push (frequency, number); heap keeps k most frequent
    heap = []
    for num, count in freq.items():
        heapq.heappush(heap, (count, num))
        if len(heap) > k:
            heapq.heappop(heap)    # evict least frequent

    return [num for count, num in heap]   # O(n log k)

    # Option B: Bucket sort O(n) — buckets indexed by frequency
    # buckets = [[] for _ in range(len(nums) + 1)]
    # for num, count in freq.items():
    #     buckets[count].append(num)
    # result = []
    # for bucket in reversed(buckets):
    #     result.extend(bucket)
    #     if len(result) >= k: break
    # return result[:k]
```

---

### 4.2 Find Median from Data Stream

*"Maintain left half as max-heap and right half as min-heap. Balance sizes."*

```
Stream: [1, 2, 3, 4, 5, ...]

Goal: find median after each insert in O(log n) time.

Idea: Split the numbers into two halves:
  small (max-heap): left half   — root = max of left = "lower median"
  large (min-heap): right half  — root = min of right = "upper median"

Invariants to maintain:
  1. All of small ≤ all of large  (partition is valid)
  2. |small| == |large|  OR  |small| == |large| + 1  (small gets extra)

Getting median:
  Odd total:  median = small[0]  (small gets the extra element)
  Even total: median = (small[0] + large[0]) / 2

Insert 1: small=[-1], large=[]   median=1
Insert 2: small=[-1], large=[2]  median=(1+2)/2=1.5
Insert 3: small=[-2,-1], large=[3]  (rebalance: took 2 from right for left)
  Wait, let me retrace properly...

  Rebalance algorithm:
  Step 1: push to small (max-heap)
  Step 2: move max of small to large (ensures small ≤ large)
  Step 3: if len(large) > len(small): move min of large back to small
```

```python
import heapq

class MedianFinder:
    def __init__(self):
        # small: max-heap for left half (negate for Python's min-heap)
        # large: min-heap for right half
        self.small: list[int] = []   # negated values
        self.large: list[int] = []

    def add_num(self, num: int) -> None:
        # Step 1: push to small (max-heap)
        heapq.heappush(self.small, -num)

        # Step 2: ensure max(small) <= min(large) — move top of small to large
        if self.large and -self.small[0] > self.large[0]:
            val = -heapq.heappop(self.small)
            heapq.heappush(self.large, val)

        # Step 3: rebalance sizes — small can have AT MOST 1 extra
        if len(self.large) > len(self.small):
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -val)

    def find_median(self) -> float:
        if len(self.small) > len(self.large):
            return float(-self.small[0])              # odd total: small gets extra
        return (-self.small[0] + self.large[0]) / 2  # even total: average of tops
```

---

### 4.3 Task Scheduler

*"Always do the most frequent available task. Use max-heap + cooldown queue."*

```
Tasks: ['A','A','A','B','B','C']   cooldown n=2

Max-heap by count: [(-3,'A'), (-2,'B'), (-1,'C')]

Use a cooldown queue: (next_available_time, remaining_count, task)
Time simulation:

time=0: pop (-3,A) → do A, cooldown: push to queue (time=3, count=2, A)
        pop (-2,B) → do B, cooldown: push (time=3, count=1, B)
time=1: no valid tasks (A due at 3, B due at 3)
        → IDLE
time=2: → IDLE
time=3: A available (count=2), B available (count=1)
        pop A (most freq): do A, push (time=6, count=1, A)
        pop B: do B, push (time=6, count=0, B)  → count=0: done
time=4: IDLE
time=5: IDLE
time=6: A available (count=1): do A → count=0: done

Total time = 7   ← (3 A's cooldown-spaced, 2 B's shared slots)

Pattern: use heapq + a regular queue for cooldown tracking.
```

---

### 4.4 Merge K Sorted Lists

*"Use a min-heap initialized with the head of each list. Pop minimum; push its successor."*

```
Lists:  [1→4→5],  [1→3→4],  [2→6]

Initial heap (value, list_index, node):
  [(1, 0, node_1_4_5), (1, 1, node_1_3_4), (2, 2, node_2_6)]

Round 1: pop (1, 0, n1). Append 1. Push (4, 0, n4).
  heap: [(1,1,n1_3_4), (2,2,n2_6), (4,0,n4_5)]

Round 2: pop (1, 1, n1_3_4). Append 1. Push (3, 1, n3_4).
  heap: [(2,2), (3,1), (4,0)]

Round 3: pop (2,2). Append 2. Push (6,2).
...
Result thread: 1→1→2→3→4→4→5→6  ✓

Time: O(N log k)  where N = total nodes, k = number of lists
  Each node is pushed and popped ONCE from the heap (O(log k) each).
```

---

## 5. Complexity Reference

| Operation                  | Time       | Notes                                  |
|----------------------------|------------|----------------------------------------|
| `heappush(h, x)`           | O(log n)   | Sift up from bottom                    |
| `heappop(h)`               | O(log n)   | Remove root, sift down                 |
| `h[0]` (peek min)          | **O(1)**   | No removal — just read root            |
| `heapify(nums)`            | **O(n)**   | Build heap from arbitrary array        |
| `heappushpop(h, x)`        | O(log n)   | Push then pop (faster than separate)   |
| `nlargest(k, iterable)`    | O(n log k) | Returns k largest elements             |
| `nsmallest(k, iterable)`   | O(n log k) | Returns k smallest elements            |

---

## 6. Python heapq Cheatsheet

```python
import heapq

h = []   # empty heap

# Push
heapq.heappush(h, 5)
heapq.heappush(h, 1)
heapq.heappush(h, 3)
# h is now [1, 5, 3] (min-heap: root=1)

# Pop (always removes and returns the MINIMUM)
heapq.heappop(h)    # → 1

# Peek minimum (O(1)) without removing
h[0]               # → 3

# Build from list (O(n)) — IN-PLACE!
nums = [3, 1, 4, 1, 5, 9, 2, 6]
heapq.heapify(nums)   # nums is now a valid min-heap

# K largest / smallest utilities
heapq.nlargest(3, nums)    # [9, 6, 5]    (uses a size-k min-heap internally)
heapq.nsmallest(3, nums)   # [1, 1, 2]   (uses a size-k max-heap internally)

# MAX-HEAP: negate values (Python trick)
max_heap = []
heapq.heappush(max_heap, -5)
heapq.heappush(max_heap, -1)
max_val = -heapq.heappop(max_heap)   # → 5 (we pushed -5; pop gives -5; negate)

# Tuples — sorted by first element (use for tie-breaking or labeled data)
heapq.heappush(h, (priority, task_id, task_name))   # sort by priority first
# If priorities equal, compare task_id, etc.

# Safe way when items aren't comparable: add a unique counter
from itertools import count
counter = count()
heapq.heappush(h, (priority, next(counter), task))   # counter breaks ties
```

---

## 7. Pattern Recognition Guide

| Problem says...                               | Think...                                    |
|-----------------------------------------------|---------------------------------------------|
| K largest / K smallest / K most frequent      | Min-heap of size k (to track k largest)    |
| Continuously find the median                  | Two heaps: small (max) + large (min)        |
| Merge K sorted lists / arrays                 | Min-heap of K heads (n log k)              |
| Schedule tasks with cooldown                  | Max-heap by frequency + time queue         |
| Running maximum/minimum as stream comes in    | Heap (or monotonic deque for sliding max)  |
| Graph shortest path (weighted)                | Min-heap by distance (Dijkstra)            |
| Kth nearest point / element                   | Max-heap of size k (negate distance)       |

---

## 8. Must-Know Problems (Heap)

| #   | Problem                              | Pattern                             | Difficulty |
|-----|--------------------------------------|-------------------------------------|-----------|
| 179 | Find Median from Data Stream         | Two heaps (max + min)               | Hard      |
| 215 | Kth Largest Element                  | Min-heap size k  OR  QuickSelect    | Medium    |
| 973 | K Closest Points to Origin           | Max-heap size k by distance²        | Medium    |
| 621 | Task Scheduler                       | Max-heap + cooldown queue           | Medium    |
| 347 | Top K Frequent Elements              | Min-heap or bucket sort             | Medium    |
| 23  | Merge K Sorted Lists                 | Min-heap by node val                | Hard      |
| 502 | IPO (Maximize Capital)               | Two heaps: capital + profit         | Hard      |
| 355 | Twitter Design (Top 10 tweets)       | Min-heap of size 10                 | Medium    |
