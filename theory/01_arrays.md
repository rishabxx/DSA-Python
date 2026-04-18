# 📦 Arrays — Complete Theory Guide

---

## 1. What is an Array?

An array is a **contiguous block of memory** where each element is stored
at a fixed offset from a base address, allowing **O(1) random access** by index.

```
Index:  [0]   [1]   [2]   [3]   [4]
        ┌─────┬─────┬─────┬─────┬─────┐
Value:  │  7  │  2  │  9  │  4  │  1  │
        └─────┴─────┴─────┴─────┴─────┘
         ↑ base address = 1000 (example)
         Each integer slot = 8 bytes (Python int on 64-bit)
         Address of arr[i] = base + i × element_size
         arr[3] lives at address 1000 + 3×8 = 1024
```

**Why O(1) access?** The CPU can directly compute the memory address of any
element without traversing the structure. This is the key advantage over linked lists.

**Python's `list` is a dynamic array:**
```python
# Python list = underlying C array of object pointers
# When capacity is exceeded, Python allocates a new array (~1.125x larger) and copies
# This is why append() is O(1) amortized but occasionally O(n)

arr = []
for i in range(5):
    arr.append(i)    # amortized O(1); occasional resize is O(n) but rare

# Negative indexing: Python wraps it for you
arr[-1]  # same as arr[len(arr)-1]  → last element
arr[-2]  # second from last
```

**Key distinction:**
- **Static array** (C/Java): fixed size declared upfront; no resizing
- **Dynamic array** (Python list): auto-resizes; amortized O(1) append

---

## 2. Complexity Cheat Sheet

| Operation         | Array (unsorted) | Array (sorted)       | Notes                          |
|-------------------|-----------------|----------------------|--------------------------------|
| Access by index   | **O(1)**        | **O(1)**             | Direct memory address          |
| Search (linear)   | O(n)            | O(n)                 | Worst case scan whole array    |
| Search (binary)   | N/A             | **O(log n)**         | Only works on sorted arrays    |
| Insert at end     | **O(1) amortized** | O(n)              | Sorted: need to shift elements |
| Insert at index i | O(n)            | O(n)                 | Must shift elements right      |
| Delete at index i | O(n)            | O(n)                 | Must shift elements left       |
| Space             | O(n)            | O(n)                 |                                |

**Why is insert/delete O(n)?**
```
Delete arr[1] from [7, 2, 9, 4, 1]:
  Before: [7, 2, 9, 4, 1]
                ↑ remove this
  Shift:  [7, 9, 4, 1, _]
               ←─────────  everyone slides left
  After:  [7, 9, 4, 1]     n-1 elements shifted → O(n)
```

---

## 3. Python Array Operations & Gotchas

```python
# ── Creation ────────────────────────────────────────────────────────────────
arr = [1, 2, 3, 4, 5]          # literal
arr = [0] * 5                  # [0,0,0,0,0] — fast initialization
arr = list(range(1, 6))        # [1,2,3,4,5]

# ⚠️ GOTCHA: 2D array initialization
matrix = [[0] * 3] * 3         # WRONG! All rows are the SAME object
matrix[0][0] = 9               # also sets matrix[1][0] and matrix[2][0]!

matrix = [[0] * 3 for _ in range(3)]  # CORRECT: each row is a new list

# ── Slicing ──────────────────────────────────────────────────────────────────
arr[1:4]    # [2, 3, 4] — elements at index 1, 2, 3 (4 exclusive)
arr[::-1]   # [5, 4, 3, 2, 1] — reversed copy
arr[::2]    # [1, 3, 5] — every 2nd element

# ── Common Operations & Their Complexity ────────────────────────────────────
arr.append(6)       # O(1) amortized — add to end
arr.pop()           # O(1) — remove from end
arr.pop(0)          # O(n) — remove from front! (shifts all elements)
arr.insert(0, 0)    # O(n) — insert at front (shifts all right)
arr.remove(3)       # O(n) — find then delete
arr.index(3)        # O(n) — linear scan to find value
3 in arr            # O(n) — linear scan
arr.sort()          # O(n log n) — Timsort in-place
sorted(arr)         # O(n log n) — returns new sorted list
```

---

## 4. Core Patterns (Deep Dives)

### 4.1 Prefix Sum
*"Precompute cumulative sums to answer range sum queries in O(1)"*

**The Core Insight:** Instead of re-summing each subarray query from scratch (O(n) each),
we do one O(n) pass upfront and each query becomes a simple subtraction.

```
Array:    [ 1,  2,  3,  4,  5 ]
           ─────────────────────
Prefix:   [ 0,  1,  3,  6, 10, 15 ]
           ↑                    ↑
          P[0]=0           P[5]=15
          (sentinel)

How it's built:
  P[0] = 0               (empty prefix)
  P[1] = P[0] + arr[0] = 1
  P[2] = P[1] + arr[1] = 3
  P[3] = P[2] + arr[2] = 6
  P[4] = P[3] + arr[3] = 10
  P[5] = P[4] + arr[4] = 15

Query: sum of arr[l..r] = P[r+1] - P[l]
  sum(arr[1..3]) = P[4] - P[1] = 10 - 1 = 9   (2+3+4 = 9 ✓)
  sum(arr[0..4]) = P[5] - P[0] = 15 - 0 = 15  ✓
```

**Why the sentinel P[0]=0?** It allows sum(arr[0..r]) = P[r+1] - P[0] = P[r+1],
without any special-casing for l=0.

```python
def build_prefix(arr):
    n = len(arr)
    prefix = [0] * (n + 1)     # one extra slot for the sentinel
    for i in range(n):
        prefix[i + 1] = prefix[i] + arr[i]
    return prefix

def range_sum(prefix, l, r):
    # sum of arr[l..r] inclusive
    return prefix[r + 1] - prefix[l]

# Advanced: prefix sum + hashmap for "subarray sum = k"
def count_subarrays_with_sum_k(arr, k):
    # Key insight: if prefix[j] - prefix[i] = k, then sum(arr[i..j-1]) = k
    # Rearranging: we want prefix[j] - k to exist in our "seen" map
    count = 0
    prefix_sum = 0
    seen = {0: 1}           # empty prefix has sum 0, seen once
    for num in arr:
        prefix_sum += num
        count += seen.get(prefix_sum - k, 0)  # how many valid i's exist?
        seen[prefix_sum] = seen.get(prefix_sum, 0) + 1
    return count
```

**When to use:** subarray sum queries, counting subarrays with given sum, running totals,
2D matrix range sums.

---

### 4.2 Two Pointers
*"Use two indices to scan the array, reducing O(n²) brute force to O(n)"*

**Works on sorted arrays** (for sum problems) or **any array** (for partitioning).

```
Sorted Array: [ 1, 3, 5, 7, 9, 11 ]   target = 10
               ↑                 ↑
              left=0           right=5

Decision rule:
  sum < target  → need a bigger number → left++  (move to larger element)
  sum > target  → need a smaller number → right-- (move to smaller element)
  sum == target → FOUND!

Step 1: left=1, right=11  sum=12 > 10  → right--
        [ 1, 3, 5, 7, 9, 11 ]
           ↑          ↑
Step 2: left=1, right=9  sum=10 == 10  ✅ FOUND!

Why this works: At each step we eliminate at least one element from consideration.
The array is sorted, so moving left right only increases sum, moving right left only decreases.
We can't miss the answer: if it exists, the pointers will meet it.
```

```python
def two_sum_sorted(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        s = nums[left] + nums[right]
        if s == target:
            return [left, right]
        elif s < target:
            left += 1    # need bigger sum → move left pointer right
        else:
            right -= 1   # need smaller sum → move right pointer left
    return []            # no pair found

# Pattern: 3Sum uses two pointers INSIDE another loop
def three_sum(nums):
    nums.sort()
    result = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i-1]:   # skip duplicates for i
            continue
        left, right = i + 1, len(nums) - 1
        while left < right:
            s = nums[i] + nums[left] + nums[right]
            if s == 0:
                result.append([nums[i], nums[left], nums[right]])
                while left < right and nums[left] == nums[left+1]:   # skip dupes
                    left += 1
                while left < right and nums[right] == nums[right-1]: # skip dupes
                    right -= 1
                left += 1; right -= 1
            elif s < 0:
                left += 1
            else:
                right -= 1
    return result
```

**When to use:** find pairs/triplets summing to target (sorted array), remove duplicates in-place,
container with most water, trapping rain water, palindrome check.

---

### 4.3 Sliding Window
*"Maintain a contiguous subarray (window) that slides across the array"*

There are **two types**:

**Fixed-size window** (size k never changes):
```
Array:  [ 2, 1, 5, 1, 3, 2 ]   window size k=3
         ╔═══════╗
         ║ 2 1 5 ║ 1  3  2    sum=8  → track max
         ╚═══════╝
           ╔═══════╗
         2 ║ 1 5 1 ║ 3  2    sum=7  (add arr[3]=1, remove arr[0]=2, sum: 8-2+1=7)
           ╚═══════╝
             ╔═══════╗
         2 1 ║ 5 1 3 ║ 2    sum=9  ← NEW MAX
             ╚═══════╝
               ╔═══════╗
         2 1 5 ║ 1 3 2 ║  sum=6
               ╚═══════╝
  Max sum = 9
```

**Variable-size window** (expands/contracts based on condition):
```
"Longest substring without repeating characters":
  s = "abcabcbb"

  Expand right until condition violated (duplicate found).
  Contract left until condition satisfied again.

  Window [a]      → valid
  Window [ab]     → valid
  Window [abc]    → valid
  Window [abca]   → 'a' repeated! Contract:
  Window [bca]    → valid
  Window [bcab]   → 'b' repeated! Contract:
  Window [cab]    → valid
  ...
  Max window length = 3 ("abc")
```

```python
# Fixed-size window — maximum sum of subarray of size k
def max_sum_k(arr, k):
    window_sum = sum(arr[:k])       # compute first window
    max_sum = window_sum
    for i in range(k, len(arr)):
        window_sum += arr[i]        # add new right element
        window_sum -= arr[i - k]   # remove left element that fell out
        max_sum = max(max_sum, window_sum)
    return max_sum

# Variable-size window — longest substring without repeats
def length_of_longest_substring(s):
    char_index = {}    # char → most recent index seen
    left = 0
    max_len = 0
    for right, ch in enumerate(s):
        if ch in char_index and char_index[ch] >= left:
            # Duplicate in window! Jump left past the old occurrence.
            # Use max() to ensure left never moves backwards!
            left = char_index[ch] + 1
        char_index[ch] = right
        max_len = max(max_len, right - left + 1)
    return max_len
```

**When to use:** max/min subarray of size k, longest substring satisfying a condition,
minimum window containing all required characters.

---

### 4.4 Kadane's Algorithm (Maximum Subarray Sum)
*"At each position, make a greedy choice: extend the previous subarray or start fresh?"*

```
Array: [ -2,  1, -3,  4, -1,  2,  1, -5,  4 ]
         ─────────────────────────────────────

At each index, we ask: "Is it better to start a new subarray here,
or to continue the previous one?"

current = max(arr[i], current + arr[i])
        = "start fresh at arr[i]" vs "extend by arr[i]"

index:    0   1   2   3   4   5   6   7   8
arr:    [-2,  1, -3,  4, -1,  2,  1, -5,  4]

i=0: current = -2            best = -2
i=1: max(1, -2+1=-1) = 1     best = 1    ← start fresh at 1
i=2: max(-3, 1-3=-2) = -2    best = 1
i=3: max(4, -2+4=2) = 4      best = 4    ← start fresh at 4
i=4: max(-1, 4-1=3) = 3      best = 4
i=5: max(2, 3+2=5) = 5       best = 5
i=6: max(1, 5+1=6) = 6       best = 6    ← NEW MAX
i=7: max(-5, 6-5=1) = 1      best = 6
i=8: max(4, 1+4=5) = 5       best = 6

Answer = 6 (subarray [4,-1,2,1] at indices 3..6)
```

**Why is starting fresh correct?** If `current + arr[i] < arr[i]`, then `current < 0`.
A negative prefix only drags down any future subarray — we're better off without it.

```python
def max_subarray(nums):
    if not nums:
        return 0
    current = best = nums[0]   # initialize with first element (can't use 0 — all negatives!)
    for num in nums[1:]:
        current = max(num, current + num)   # extend or restart
        best = max(best, current)
    return best

# Edge cases:
# [−5]         → −5 (all negative: must pick at least one element)
# [−5, −3, −1] → −1 (pick the least negative)
# [5, 4, −1, 7, 8] → 23 (entire array)
```

---

### 4.5 Prefix Products (Product Except Self)
*"Use two passes — left products then right products — to avoid division"*

**Why no division?** The problem constraints say "no division" and handles zeros.
Division would fail when any element is 0.

```
Input:  [ 1,  2,  3,  4 ]

LEFT PASS (product of all elements to the LEFT of index i):
result: [ 1,  1,  2,  6 ]
  result[0] = 1            (nothing to the left)
  result[1] = 1            (only arr[0]=1 to the left)
  result[2] = 1×2 = 2     (arr[0]×arr[1])
  result[3] = 1×2×3 = 6   (arr[0]×arr[1]×arr[2])

RIGHT PASS (multiply in the product of all elements to the RIGHT):
  We keep a running suffix product and multiply into result in reverse.

  suffix starts at 1
  i=3: result[3] *= 1       → 6×1=6     then suffix = 4
  i=2: result[2] *= 4       → 2×4=8     then suffix = 4×3=12
  i=1: result[1] *= 12      → 1×12=12   then suffix = 12×2=24
  i=0: result[0] *= 24      → 1×24=24

Output: [ 24, 12,  8,  6 ]
Verify: 24=2×3×4, 12=1×3×4, 8=1×2×4, 6=1×2×3  ✓
```

```python
def product_except_self(nums):
    n = len(nums)
    result = [1] * n

    # Left pass: result[i] = product of all elements to the LEFT
    prefix = 1
    for i in range(n):
        result[i] = prefix
        prefix *= nums[i]       # update running left product

    # Right pass: multiply in product of all elements to the RIGHT
    suffix = 1
    for i in range(n - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]       # update running right product

    return result
# Time O(n), Space O(1) extra (output array doesn't count)
```

---

### 4.6 Dutch National Flag (3-way Partition)
*"Sort 0s, 1s, 2s in one pass using three pointers"*

```
Initial: [ 2, 0, 2, 1, 1, 0 ]
          ↑                 ↑
         low=0            high=5
         mid=0

Invariant maintained at all times:
  arr[0..low-1]   = all 0s   (sorted left section)
  arr[low..mid-1] = all 1s   (sorted middle section)
  arr[mid..high]  = unknown  (to be processed)
  arr[high+1..n]  = all 2s   (sorted right section)

Step by step:
  mid=0: arr[0]=2 → swap(mid,high), high-- → [0,0,2,1,1,2] high=4
         (swapped 2 to the right, don't increment mid — new val unknown)
  mid=0: arr[0]=0 → swap(low,mid), low++, mid++ → [0,0,2,1,1,2] low=1,mid=1
  mid=1: arr[1]=0 → swap(low,mid), low++, mid++ → low=2,mid=2
  mid=2: arr[2]=2 → swap(mid,high), high-- → arr=[0,0,1,1,2,2] high=3
  mid=2: arr[2]=1 → mid++ → mid=3
  mid=3: arr[3]=1 → mid++ → mid=4 > high=3 → DONE

Final: [0, 0, 1, 1, 2, 2]  ✓
```

```python
def sort_colors(nums):
    low = mid = 0
    high = len(nums) - 1
    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1    # we know the swapped-in value is safe (was from [low..mid-1] = 1s)
        elif nums[mid] == 1:
            mid += 1    # already in correct section, just advance
        else:           # nums[mid] == 2
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1   # don't advance mid: the swapped-in value is unknown
```

---

### 4.7 Floyd's Cycle Detection (Find Duplicate Number)
*"Treat the array as a linked list (value = next index) and apply fast/slow pointers"*

```
Array (values 1..n, one duplicate): [1, 3, 4, 2, 2]
Index:                               0  1  2  3  4

Model: treat arr[i] as "the next node after i"
  Start at index 0:
    slow: 0 → arr[0]=1 → arr[1]=3 → arr[3]=2 → arr[2]=4 → arr[4]=2 → ...
    fast: 0 → arr[arr[0]]=3 → arr[arr[3]]=arr[2]=4 → arr[arr[4]]=arr[2]=4 → ...

Phase 1 — find meeting point:
  Step 1: slow=1,  fast=3
  Step 2: slow=3,  fast=4
  Step 3: slow=2,  fast=2  ← MEET at index 2

Phase 2 — find cycle entry (= duplicate):
  Reset slow=0, keep fast=2
  Move both ONE step:
  Step 1: slow=1,  fast=4   (fast: arr[2]=4)
  Step 2: slow=3,  fast=2   (fast: arr[4]=2)
  Step 3: slow=2,  fast=2   ← MEET at 2 = duplicate! ✓
```

```python
def find_duplicate(nums):
    # Phase 1: find where slow and fast meet
    slow = fast = nums[0]
    while True:
        slow = nums[slow]           # move 1 step
        fast = nums[nums[fast]]     # move 2 steps
        if slow == fast:
            break

    # Phase 2: find the entry point of the cycle
    slow = nums[0]                  # reset slow to start
    while slow != fast:
        slow = nums[slow]           # both move 1 step now
        fast = nums[fast]
    return slow                     # they meet at the duplicate
```

---

### 4.8 Merge Intervals
*"Sort by start time, greedily merge overlapping intervals"*

```
Intervals (unsorted): [[1,3], [8,10], [2,6], [15,18]]

After sort by start:  [[1,3], [2,6], [8,10], [15,18]]

Visualize on number line:
  1───3
  2─────6      ← overlaps with [1,3] since 2 ≤ 3
        8──10  ← gap: 8 > 6, no overlap
                 15──18

Merge process:
  result = [[1,3]]
  [2,6]: 2 ≤ 3 (result[-1][1]) → merge: result[-1][1] = max(3,6) = 6  → [[1,6]]
  [8,10]: 8 > 6 → no overlap → append           → [[1,6],[8,10]]
  [15,18]: 15 > 10 → no overlap → append        → [[1,6],[8,10],[15,18]]
```

```python
def merge_intervals(intervals):
    if not intervals:
        return []
    intervals.sort(key=lambda x: x[0])    # sort by start time
    result = [intervals[0]]
    for start, end in intervals[1:]:
        if start <= result[-1][1]:         # overlapping
            result[-1][1] = max(result[-1][1], end)   # extend the merged interval
        else:
            result.append([start, end])    # no overlap, start new interval
    return result
```

---

## 5. Binary Search on Arrays

*"Halve the search space at each step — requires sorted (or sortable) data"*

```
Sorted: [ 1, 3, 5, 7, 9, 11, 13 ]
         lo=0              hi=6

Round 1: mid = (0+6)//2 = 3  → arr[3]=7
         target=9 > 7  → lo = mid+1 = 4    (right half only)

         [ 1, 3, 5, 7, 9, 11, 13 ]
                      lo=4  hi=6
Round 2: mid = (4+6)//2 = 5  → arr[5]=11
         target=9 < 11 → hi = mid-1 = 4    (left half only)

         mid = 4 → arr[4]=9 == target  ✅

Why (lo+hi)//2 can overflow in some languages (not Python):
  In C/Java: lo + hi can overflow for large integers.
  Fix: mid = lo + (hi - lo) // 2    (Python ints never overflow)
```

```python
def binary_search(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            lo = mid + 1    # target in right half
        else:
            hi = mid - 1   # target in left half
    return -1               # not found

# Template for "find leftmost insertion point" (lower_bound):
def lower_bound(arr, target):
    lo, hi = 0, len(arr)   # hi = len(arr) for insertion point
    while lo < hi:          # strict less-than (not <=)
        mid = (lo + hi) // 2
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid        # keep hi in range; could be target
    return lo               # index where target would be inserted
```

---

## 6. Pattern Recognition Guide

| Problem says...                           | Think...                         |
|-------------------------------------------|----------------------------------|
| Sorted array, find target                 | Binary Search                    |
| Range sum queries on fixed array          | Prefix Sum                       |
| Count subarrays with sum = k             | Prefix Sum + HashMap             |
| Longest/shortest subarray with condition  | Sliding Window (variable)        |
| Max/min sum of fixed-size subarray        | Sliding Window (fixed)           |
| Pairs summing to target (sorted)          | Two Pointers                     |
| Triplets summing to 0                     | Sort + Two Pointers in loop      |
| Maximum contiguous subarray sum           | Kadane's Algorithm               |
| Product of array except self              | Prefix × Suffix Products         |
| Sort 0s, 1s, 2s in-place                 | Dutch National Flag              |
| Find duplicate (values 1..n)              | Floyd's Tortoise & Hare          |
| Overlapping intervals                     | Sort by start + Greedy Merge     |
| No extra space, in-place partition        | Two/Three Pointers               |

---

## 7. Common Mistakes & Edge Cases

```python
# Mistake 1: Out-of-bounds in two-pointer
while left < right:   # CORRECT: use <, not <=, to avoid crossing

# Mistake 2: Off-by-one in binary search
while lo <= hi:       # CORRECT for exact search
while lo < hi:        # CORRECT for lower_bound / first-occurrence problems

# Mistake 3: Forgetting to handle empty array
if not nums: return 0  # always check this first

# Mistake 4: 2D array aliasing (see Section 3)
matrix = [[0] * 3 for _ in range(3)]  # correct initialization

# Mistake 5: Modifying array while iterating
# Never do: for i, x in enumerate(arr): arr.remove(x)
# Use a filter or two-pointer in-place approach instead

# Edge cases to always think about:
# - Empty array []
# - Single element [5]
# - All same elements [3,3,3]
# - All negatives [-1,-2,-3]
# - Already sorted [1,2,3,4]
# - Reverse sorted [4,3,2,1]
```

---

## 8. Interview Tips

1. **Ask clarifying questions first:** Is the array sorted? Can elements repeat?
   Can I modify the input? What are the value ranges? Can there be negatives?

2. **Brute force first:** State the O(n²) or O(n³) solution, then optimize.
   This shows you understand the problem before reaching for clever tricks.

3. **Visualize with 5-7 elements:** Draw out the array and step through
   your algorithm manually before coding. Catches ~80% of off-by-one bugs.

4. **Name your variables well:** `left/right` for two pointers,
   `slow/fast` for Floyd's, `window_sum` for sliding window.

5. **Handle edge cases explicitly:** Start your solution by handling empty
   arrays, single elements, and all-negative arrays.

---

## 9. Must-Know Problems (Arrays)

| #  | Problem                    | Pattern                      | Difficulty |
|----|----------------------------|------------------------------|-----------|
| 1  | Two Sum                    | HashMap                      | Easy      |
| 2  | Best Time Buy/Sell Stock   | One-pass greedy              | Easy      |
| 3  | Contains Duplicate         | HashSet                      | Easy      |
| 4  | Product Except Self        | Prefix × Suffix              | Medium    |
| 5  | Maximum Subarray           | Kadane's                     | Medium    |
| 6  | Maximum Product Subarray   | DP with sign tracking        | Medium    |
| 7  | Find Min in Rotated Array  | Binary Search                | Medium    |
| 8  | Search in Rotated Array    | Binary Search with pivot     | Medium    |
| 9  | 3Sum                       | Sort + Two Pointers          | Medium    |
| 10 | Container With Most Water  | Two Pointers                 | Medium    |
| 11 | Trapping Rain Water        | Two Pointers / Prefix Max    | Hard      |
| 14 | Merge Intervals            | Sort + Greedy                | Medium    |
| 17 | Sort Colors (0,1,2)        | Dutch National Flag          | Medium    |
| 18 | Subarray Sum Equals K      | Prefix Sum + HashMap         | Medium    |
| 19 | Next Permutation           | In-place array manipulation  | Medium    |
| 20 | Spiral Matrix              | Layer-by-layer simulation    | Medium    |
