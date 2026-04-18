# ↕️ Sorting & ⚙️ Bit Manipulation — Complete Theory Guide

---

# PART 1: SORTING

## 1. Why Sorting Matters in DSA

Sorting transforms an **unsorted, unstructured problem** into one where you can
exploit ORDER to solve things that would otherwise require O(n²) or O(n³).

- 2Sum (pairs summing to target): **O(n²)** brute → **O(n)** after sorting + two pointers
- 3Sum: **O(n³)** brute → **O(n²)** after sorting + fix-one + two-pointers
- Finding duplicates: **O(n²)** brute → **O(n)** after sort (adjacent duplicates)

**"When stuck, try sorting first."** It's a free O(n log n) step that often unlocks faster approaches.

---

## 2. Sorting Algorithm Reference

```
┌──────────────┬────────────┬────────────┬───────────┬──────────┬─────────┐
│ Algorithm    │ Best       │ Average    │ Worst     │ Space    │ Stable? │
├──────────────┼────────────┼────────────┼───────────┼──────────┼─────────┤
│ Bubble Sort  │ O(n)       │ O(n²)      │ O(n²)     │ O(1)     │ Yes     │
│ Selection    │ O(n²)      │ O(n²)      │ O(n²)     │ O(1)     │ No      │
│ Insertion    │ O(n)       │ O(n²)      │ O(n²)     │ O(1)     │ Yes     │
│ Merge Sort   │ O(n log n) │ O(n log n) │ O(n log n)│ O(n)     │ Yes     │
│ Quick Sort   │ O(n log n) │ O(n log n) │ O(n²)     │ O(log n) │ No      │
│ Heap Sort    │ O(n log n) │ O(n log n) │ O(n log n)│ O(1)     │ No      │
│ Counting     │ O(n+k)     │ O(n+k)     │ O(n+k)    │ O(k)     │ Yes     │
│ Radix Sort   │ O(nk)      │ O(nk)      │ O(nk)     │ O(n+k)   │ Yes     │
│ Timsort(Py)  │ O(n)       │ O(n log n) │ O(n log n)│ O(n)     │ Yes     │
└──────────────┴────────────┴────────────┴───────────┴──────────┴─────────┘

STABLE = equal elements maintain their original relative order.
  Important when sorting by ONE key while preserving another order.

Python's sort is Timsort: best case O(n) for nearly-sorted data.
```

---

## 3. Merge Sort (Divide & Conquer)

*"Split into halves, sort each half recursively, then merge two sorted halves."*

```
         [5, 3, 8, 1, 9, 2, 7, 4]         ← split
              /              \
       [5, 3, 8, 1]     [9, 2, 7, 4]      ← split again
        /       \           /      \
    [5, 3]   [8, 1]     [9, 2]  [7, 4]    ← split until size 1
     / \       / \        / \      / \
   [5] [3]  [8] [1]    [9] [2]  [7] [4]  ← base cases
     \ /      \ /         \ /      \ /
   [3,5]    [1,8]        [2,9]    [4,7]   ← merge sorted pairs
       \       /               \    /
      [1,3,5,8]              [2,4,7,9]    ← merge sorted halves
               \                /
           [1,2,3,4,5,7,8,9]             ← fully sorted!

MERGE step (two pointers on sorted halves):
  left=[1,3,5,8]    right=[2,4,7,9]
     i=0               j=0
  1 < 2 → take 1, i++     → result=[1]
  3 > 2 → take 2, j++     → result=[1,2]
  3 < 4 → take 3, i++     → result=[1,2,3]
  5 > 4 → take 4, j++     → result=[1,2,3,4]
  5 < 7 → take 5, i++     → result=[1,2,3,4,5]
  8 > 7 → take 7, j++     → result=[1,2,3,4,5,7]
  8 < 9 → take 8, i++     → result=[1,2,3,4,5,7,8]
  take 9                   → result=[1,2,3,4,5,7,8,9] ✓
```

```python
def merge_sort(nums: list[int]) -> list[int]:
    if len(nums) <= 1:
        return nums

    mid = len(nums) // 2
    left  = merge_sort(nums[:mid])     # sort left half
    right = merge_sort(nums[mid:])     # sort right half

    return merge(left, right)          # merge two sorted halves

def merge(left: list[int], right: list[int]) -> list[int]:
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])    # append any remaining elements
    result.extend(right[j:])
    return result
```

**Why O(n log n)?**  log n levels of recursion, each level does O(n) work (merging). 

---

## 4. Quick Sort (Partition-Based)

*"Pick a pivot, put smaller elements left, larger right, pivot is now in final position. Recurse."*

```
[5, 3, 8, 1, 9, 2, 7, 4]   Choose pivot = 4 (last element)

Lomuto Partition — scan with boundary pointer i:
  i starts BEFORE array. j scans from 0 to n-2.
  If arr[j] <= pivot: i++, swap arr[i] and arr[j]

  j=0: arr[0]=5 > 4 → skip
  j=1: arr[1]=3 < 4 → i=0, swap(5,3)=[3,5,8,1,9,2,7,4]
  j=2: arr[2]=8 > 4 → skip
  j=3: arr[3]=1 < 4 → i=1, swap(5,1)=[3,1,8,5,9,2,7,4]
  j=4: arr[4]=9 > 4 → skip
  j=5: arr[5]=2 < 4 → i=2, swap(8,2)=[3,1,2,5,9,8,7,4]
  j=6: arr[6]=7 > 4 → skip
  End: swap(arr[i+1], pivot)=[3,1,2,4,9,8,7,5]
                                    ↑ pivot 4 is at index 3 FINAL POSITION!

Left subarray  [3,1,2] → recurse
Right subarray [9,8,7,5] → recurse

AVERAGE: O(n log n)   WORST (sorted + last pivot): O(n²)
Fix: choose pivot randomly! → O(n log n) expected with very high probability
```

```python
import random

def quick_sort(nums: list[int], lo: int = 0, hi: int = None) -> None:
    """In-place quicksort."""
    if hi is None:
        hi = len(nums) - 1
    if lo >= hi:
        return

    pivot_idx = partition(nums, lo, hi)
    quick_sort(nums, lo, pivot_idx - 1)    # sort left partition
    quick_sort(nums, pivot_idx + 1, hi)   # sort right partition

def partition(nums: list[int], lo: int, hi: int) -> int:
    # Random pivot to avoid worst-case O(n²) on sorted input
    rand_idx = random.randint(lo, hi)
    nums[rand_idx], nums[hi] = nums[hi], nums[rand_idx]

    pivot = nums[hi]
    i = lo - 1   # boundary: everything left of i is ≤ pivot

    for j in range(lo, hi):
        if nums[j] <= pivot:
            i += 1
            nums[i], nums[j] = nums[j], nums[i]

    nums[i+1], nums[hi] = nums[hi], nums[i+1]   # place pivot in final position
    return i + 1
```

---

## 5. QuickSelect — Kth Largest in O(n) Average

*"Like quicksort, but only recurse on the ONE side containing the target index."*

```
[3, 2, 1, 5, 6, 4]   k=2 → 2nd largest = (n-k)-th smallest = index 4

partition([3,2,1,5,6,4]) → pivot=4 lands at index 3
  Left: [3,2,1]   Right: [6,5]
  Target index = 4 → in right partition (index > 3) → recurse right
    partition([6,5]) → pivot=5 at index 4
    Target = 4 → FOUND! return nums[4] = 5

Answer: 5  ✓
Time: O(n) average, O(n²) worst with random pivot → O(n) expected
```

```python
def find_kth_largest(nums: list[int], k: int) -> int:
    target = len(nums) - k   # convert to "index of kth largest in sorted order"
    lo, hi = 0, len(nums) - 1

    while lo < hi:
        pivot_idx = partition(nums, lo, hi)
        if pivot_idx == target:
            return nums[pivot_idx]
        elif pivot_idx < target:
            lo = pivot_idx + 1   # target is in the right half
        else:
            hi = pivot_idx - 1   # target is in the left half

    return nums[lo]
```

---

## 6. Counting Sort & Dutch Flag (Non-Comparison O(n))

*"When values are bounded by a small range k, count occurrences instead of comparing."*

```
Sort Colors: 3 colors (0, 1, 2) — Dutch National Flag O(n) O(1)

[2, 0, 2, 1, 1, 0]    three pointers: low, mid, high

Invariant:
  [0..low-1]  = all 0s
  [low..mid-1] = all 1s
  [mid..high]  = unknown
  [high+1..n-1] = all 2s

Step:
  mid=0, lo=0, hi=5
  arr[mid]=2 → swap(arr[mid], arr[hi]), hi-- → mid stays
  ...
  arr[mid]=0 → swap(arr[lo], arr[mid]), lo++, mid++
  ...
  Result: [0,0,1,1,2,2]  ✓
```

```python
def sort_colors(nums: list[int]) -> None:
    """Dutch National Flag — O(n) time, O(1) space."""
    lo, mid, hi = 0, 0, len(nums) - 1

    while mid <= hi:
        if nums[mid] == 0:
            nums[lo], nums[mid] = nums[mid], nums[lo]
            lo += 1
            mid += 1                  # 0 placed, mid advances
        elif nums[mid] == 1:
            mid += 1                  # 1 is in correct region
        else:   # nums[mid] == 2
            nums[mid], nums[hi] = nums[hi], nums[mid]
            hi -= 1                   # swap 2 to end; don't advance mid (unknown swap)
```

---

## 7. Python Sorting Utilities

```python
# Basic sort (in-place, stable)
nums.sort()                          # ascending
nums.sort(reverse=True)              # descending
nums.sort(key=lambda x: abs(x))      # custom key

# Sort returns new list (doesn't mutate)
new = sorted(nums)
new = sorted(nums, key=len)          # sort strings by length

# Sort with multiple keys (tuple comparison)
pairs = [(1, 3), (1, 2), (2, 1)]
pairs.sort(key=lambda x: (x[0], x[1]))   # primary then secondary

# Sort with functools.cmp_to_key (when you have a comparator)
from functools import cmp_to_key
nums.sort(key=cmp_to_key(lambda a, b: a - b))  # ascending comparator

# Largest number problem: sort by string representation
nums = [10, 2, 9, 3]
nums.sort(key=cmp_to_key(lambda a, b:
    1 if str(a)+str(b) > str(b)+str(a) else -1), reverse=True)
# → "9", "3", "2", "10" ordered for max concatenated number
```

---

# PART 2: BIT MANIPULATION

## 8. Binary Numbers Refresher

```
Decimal 13 in binary (8-bit):
  Bit position:  7    6    5    4    3    2    1    0
  Bit value:    128   64   32   16   8    4    2    1
  13 in bits:    0    0    0    0    1    1    0    1
                                    ↑    ↑         ↑
                                    8  + 4  +  0 + 1 = 13  ✓

Two's complement (how negative numbers are stored):
  ~n = -(n+1)  in Python's arbitrary precision integers
  -1 = all 1s in 32-bit: 11111111 11111111 11111111 11111111
  For 32-bit problems: use & 0xFFFFFFFF to mask to 32 bits
```

---

## 9. Bitwise Operators (With Truth Tables)

```
OPERATION   SYMBOL   RULE                    EXAMPLE (a=5=0101, b=3=0011)
─────────────────────────────────────────────────────────────────────────
AND           &       1 only if BOTH are 1   5 & 3  = 0001 = 1
OR            |       1 if EITHER is 1       5 | 3  = 0111 = 7
XOR           ^       1 if EXACTLY one is 1  5 ^ 3  = 0110 = 6
NOT           ~       Flip all bits          ~5     = -6 (two's complement)
Left shift    <<      n << k = n * 2^k       5 << 1 = 0b1010 = 10
Right shift   >>      n >> k = n // 2^k      5 >> 1 = 0b0010 = 2

Critical XOR properties (used everywhere!):
  a ^ a = 0           (self-cancellation)
  a ^ 0 = a           (identity)
  a ^ b ^ a = b       (one cancel, other survives)
  XOR is commutative and associative
```

---

## 10. Core Bit Tricks (Visual)

### 10.1 Count Set Bits — n & (n-1) trick

```
Count the number of 1-bits in n=13 (binary 1101):

Method 1 (check each bit): O(32) always
  13 & 1 = 1  (odd)  count=1
  13>>1=6, 6&1=0      count=1
  6>>1=3, 3&1=1       count=2
  3>>1=1, 1&1=1       count=3
  1>>1=0 → done. Answer=3

Better Method — n & (n-1) CLEARS the lowest set bit: O(set_bits)
  n=1101  n-1=1100   n&(n-1)=1100   count=1
  n=1100  n-1=1011   n&(n-1)=1000   count=2
  n=1000  n-1=0111   n&(n-1)=0000   count=3
  n=0 → STOP!

  Why n&(n-1) clears lowest set bit:
  n-1 flips the rightmost 1-bit and all trailing 0s after it.
  n & (n-1) therefore kills exactly that bit.
```

```python
def hammingWeight(n: int) -> int:
    count = 0
    while n:
        n &= (n - 1)    # clear the lowest set bit
        count += 1
    return count
```

### 10.2 Single Number — XOR cancellation

```
nums = [4, 1, 2, 1, 2]   One number appears once, rest appear twice.

XOR all: 4 ^ 1 ^ 2 ^ 1 ^ 2
       = 4 ^ (1^1) ^ (2^2)
       = 4 ^  0    ^  0
       = 4  ✓

Why? All pairs cancel (a^a=0). Only the single remains.

Extension: Two singles [1,2,1,3,2,5]:
  XOR all → 3^5 = 110 ^ 101 = 011 → some non-zero bits differ between 3 and 5.
  Pick any differing bit (say bit 0): split items into those WITH vs WITHOUT that bit.
  XOR each group separately → each group contains ONE of the singles → found both!
```

### 10.3 Missing Number

```
Array [0,1,3] should contain 0..3. Missing = 2.

Method 1 — Math:   expected_sum = n*(n+1)//2 = 6. actual = 4. missing = 2  ✓
Method 2 — XOR:
  XOR all indices 0..n: 0^1^2^3 = 0
  XOR with array:      ^0^1^3   = 0^0^1^1^2^3^3 = 2  ✓
  (all appear twice except missing → all cancel except missing!)
```

### 10.4 Power of Two

```
Is 8 a power of 2?
  8  = 1000
  7  = 0111
  8&7= 0000 = 0  → YES, power of 2  ✓

Is 6 a power of 2?
  6  = 0110
  5  = 0101
  6&5= 0100 ≠ 0  → NOT power of 2  ✓

General rule: n is power of 2   iff   n > 0   AND   n & (n-1) == 0
  Powers of 2 have exactly ONE set bit.
  n-1 flips that bit and sets all lower bits → AND = 0.
```

### 10.5 Subset Enumeration with Bitmask

```
Set = {A, B, C}. Enumerate ALL subsets (2^3 = 8 total):

Mask 000 → {}          Mask 001 → {A}
Mask 010 → {B}         Mask 011 → {A,B}
Mask 100 → {C}         Mask 101 → {A,C}
Mask 110 → {B,C}       Mask 111 → {A,B,C}

Bit k set in mask → element k is in the subset!
```

```python
def all_subsets(nums: list) -> list[list]:
    n = len(nums)
    result = []
    for mask in range(1 << n):    # 1 << n = 2^n
        subset = []
        for k in range(n):
            if mask & (1 << k):   # check if bit k is set
                subset.append(nums[k])
        result.append(subset)
    return result
```

### 10.6 Count Bits 0..n — DP + Bits

```
dp[i] = popcount(i) = number of 1-bits in i

Key recurrence: dp[i] = dp[i >> 1] + (i & 1)
  = (popcount of i without its last bit) + (last bit of i)

dp[0] = 0 (0b0)
dp[1] = dp[0] + 1 = 1    (0b1, last bit=1)
dp[2] = dp[1] + 0 = 1    (0b10, shift to 0b1=dp[1]=1; last bit=0)
dp[3] = dp[1] + 1 = 2    (0b11 → 0b1+last=1 → 1+1=2)
dp[4] = dp[2] + 0 = 1    (0b100 → 0b10=1; last=0 → 1+0=1)
dp[5] = dp[2] + 1 = 2    (0b101 → 0b10=1; last=1 → 1+1=2)
dp[6] = dp[3] + 0 = 2    (0b110 → 0b11=2; last=0)
dp[7] = dp[3] + 1 = 3    (0b111 → 0b11=2; last=1)
```

```python
def count_bits(n: int) -> list[int]:
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i >> 1] + (i & 1)   # right shift removes last bit; last bit via &1
    return dp
```

---

## 11. Bit Manipulation in Sorting Context

```
Bucket Sort / Custom Sort with Bitmask:
  Anagram grouping: sort each word's characters as key
    "eat" → sorted="aet"   key for hashmap grouping

  Counting sort for small integers (e.g., sort 0s,1s,2s):
    Dutch National Flag (3-way partition) — O(n), O(1)

  OR: counting_sort with range k:
    count = [0] * (k+1)
    for x in nums: count[x] += 1
    result = []
    for val, freq in enumerate(count):
        result.extend([val] * freq)
```

---

## 12. Pattern Recognition Guide

### Sorting
| Problem says...                             | Think...                                  |
|---------------------------------------------|-------------------------------------------|
| Sort arbitrary array                        | Python `sorted()` / Timsort O(n log n)    |
| Sort with custom comparator                 | `key=` lambda or `cmp_to_key`             |
| Linear time sort (small integer range)      | Counting sort / Dutch flag                |
| Find kth largest / smallest                 | QuickSelect (avg O(n)) OR heap (O(n log k))|
| Merge sorted sequences                      | Merge Sort logic / min-heap               |
| Sort stabilizes, then sort again            | Two-key tuple sort (stable property)      |

### Bit Manipulation
| Problem says...                              | Think...                                  |
|----------------------------------------------|-------------------------------------------|
| Count bits / ones in number                  | `n & (n-1)` loop or dp[i>>1]+(i&1)       |
| Single unpaired number                       | XOR all elements                          |
| Missing number in 0..n                       | XOR or math sum formula                   |
| Check power of 2                             | `n > 0 and n & (n-1) == 0`               |
| Flip/set/clear specific bit k                | OR / AND+NOT / XOR with `1 << k` mask    |
| Enumerate all subsets                        | Bitmask 0 to 2^n-1                        |
| Two missing/extra numbers                    | XOR all → find differing bit → split      |

---

## 13. Must-Know Problems

| #   | Problem                     | Pattern                          | Difficulty |
|-----|-----------------------------|----------------------------------|-----------|
| -   | Merge Sort (implement)      | Divide & conquer recursion       | Medium    |
| -   | Quick Sort (implement)      | Partition + random pivot         | Medium    |
| 215 | Kth Largest Element         | QuickSelect or min-heap          | Medium    |
| 75  | Sort Colors                 | Dutch National Flag (3-pointer)  | Medium    |
| 179 | Largest Number              | Custom comparator (cmp_to_key)   | Medium    |
| 912 | Sort an Array               | Implement merge sort             | Medium    |
| 191 | Number of 1 Bits            | n & (n-1) trick                  | Easy      |
| 136 | Single Number               | XOR all                          | Easy      |
| 268 | Missing Number              | XOR or math                      | Easy      |
| 338 | Counting Bits               | DP + bit shift                   | Easy      |
| 231 | Power of Two                | n & (n-1) == 0                   | Easy      |
| 190 | Reverse Bits                | Build bit by bit (32 iterations) | Easy      |
