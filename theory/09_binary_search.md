# 🔍 Binary Search — Complete Theory Guide

---

## 1. What is Binary Search?

Binary Search is an algorithm that finds items in a **sorted** (monotonic) collection by
repeatedly **halving the search space**. Each step eliminates half of the remaining
candidates — giving **O(log n)** time instead of O(n) linear search.

```
Why O(log n)?
  n=1,000,000 elements → at most 20 steps (log₂(1,000,000) ≈ 20)
  Each step halves: 1M → 500K → 250K → ... → 1 → done.

Array: [-1, 0, 3, 5, 9, 12]    target = 9
        ↑              ↑
       lo=0           hi=5

Step 1: mid = (0+5)//2 = 2 → arr[2]=3  < 9  → lo = mid+1 = 3
        (9 > 3, so it must be in the RIGHT half)
        [-1, 0, 3, 5, 9, 12]
                  ↑       ↑
                 lo=3    hi=5

Step 2: mid = (3+5)//2 = 4 → arr[4]=9 == 9  ✓ FOUND at index 4

WHY it's correct: if arr[mid] < target, the target CAN'T be in [lo..mid]
  (sorted array: everything ≤ arr[mid] < target). Safe to set lo = mid+1.
  Vice versa for arr[mid] > target.
```

---

## 2. The Three Templates

Understanding WHICH template to use for which problem is the key to binary search mastery.

### Template 1: Find Exact Target
*"Is this specific value in the array?"*

```python
def binary_search(nums: list[int], target: int) -> int:
    lo, hi = 0, len(nums) - 1

    while lo <= hi:            # ← INCLUSIVE: lo can equal hi (1-element range)
        mid = (lo + hi) // 2   # ← integer division; Python handles big numbers fine
        if nums[mid] == target:
            return mid         # ← found it!
        elif nums[mid] < target:
            lo = mid + 1       # ← target in right half (exclude mid)
        else:
            hi = mid - 1       # ← target in left half (exclude mid)

    return -1                  # ← loop ends: lo > hi → target not in array

# Loop invariant: target is always in nums[lo..hi] if it exists.
# When lo > hi, the range is empty → target not found.
```

**When loop ends:** `lo = hi + 1`. The range `[lo, hi]` is now empty.

### Template 2: Find Leftmost (Lower Bound)
*"First position where condition becomes TRUE"*

```python
def lower_bound(nums: list[int], target: int) -> int:
    """Returns first index where nums[idx] >= target.
       If all elements < target, returns len(nums)."""
    lo, hi = 0, len(nums)     # ← hi = len(nums) (one past last valid index)

    while lo < hi:             # ← STRICT <: lo and hi will converge to same point
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1       # ← mid is definitely NOT the answer (too small)
        else:
            hi = mid           # ← mid COULD be the answer; keep it in range

    return lo   # ← lo == hi: the first position where nums[x] >= target
```

**Think of it as:** binary searching for the leftmost boundary between
"FALSE" elements (< target) and "TRUE" elements (≥ target).

```
Array: [1, 2, 4, 4, 6]   target = 4
        F  F  T  T  T     (T = nums[i] >= target)
                ↑
           lower_bound = 2  (first 'T')
```

### Template 3: Find Rightmost (Upper Bound)
*"Last position satisfying condition — just past the target's right edge"*

```python
def upper_bound(nums: list[int], target: int) -> int:
    """Returns first index where nums[idx] > target.
       All index < result have nums[x] <= target."""
    lo, hi = 0, len(nums)

    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] <= target:
            lo = mid + 1       # ← mid is too small or equal; everything ≤ goes left
        else:
            hi = mid           # ← mid > target; could be the boundary

    return lo   # ← first index where nums[x] > target
    # To get the LAST index where nums[x] == target: return lo - 1

# Example:
# [1, 2, 4, 4, 6]  target=4
# upper_bound returns 4 (index of 6)
# last occurrence of 4 = upper_bound - 1 = 3  ✓
```

---

## 3. Core Patterns (Deep Dives)

### 3.1 Search in Rotated Sorted Array
*"One half is always sorted — use that to decide which half the target is in"*

```
Array = [4, 5, 6, 7, 0, 1, 2]   target = 0

A rotated sorted array has ONE inflection point (where rotation happened).
At any mid point, AT LEAST ONE of the two halves [lo..mid] or [mid..hi] is sorted.

Step 1:  lo=0, hi=6, mid=3   arr=[4,5,6,7,0,1,2]
         Is left half sorted? arr[lo]=4 <= arr[mid]=7 → YES
         Is target=0 in [4..7]? NO (0 < 4)
         → target must be in RIGHT half → lo = mid+1 = 4

Step 2:  lo=4, hi=6, mid=5   arr[4..6]=[0,1,2]
         Is left half sorted? arr[lo]=0 <= arr[mid]=1 → YES
         Is target=0 in [0..1]? YES (0 >= 0 and 0 <= 1)
         → target in LEFT half → hi = mid-1 = 4

Step 3:  lo=4, hi=4, mid=4  arr[4]=0 == target → FOUND ✓
```

```python
def search_rotated(nums: list[int], target: int) -> int:
    lo, hi = 0, len(nums) - 1

    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid

        # Determine which half is sorted
        if nums[lo] <= nums[mid]:
            # LEFT half [lo..mid] is sorted (no rotation in this range)
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1    # target is in sorted left half
            else:
                lo = mid + 1    # target is in right half
        else:
            # RIGHT half [mid..hi] is sorted (rotation is in left half)
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1    # target is in sorted right half
            else:
                hi = mid - 1    # target is in left half

    return -1
```

### 3.2 Binary Search on Answer (Minimize Maximum / Maximize Minimum)
*"When you need the minimum value of X such that condition(X) is satisfiable"*

```
INSIGHT: Many problems have a hidden binary search structure!
  "Find minimum speed k to finish in h hours" → binary search on k
  "Find minimum capacity to ship in D days" → binary search on capacity

The KEY property: if k works, then k+1 also works (monotone feasibility).
So we can binary search: what's the smallest k that works?

Template for "find minimum X that satisfies condition":
  lo, hi = lower_possible_value, upper_possible_value
  while lo < hi:
      mid = (lo + hi) // 2
      if is_feasible(mid):
          hi = mid           # mid works, try smaller
      else:
          lo = mid + 1       # mid doesn't work, must go bigger
  return lo

Koko Eating Bananas:
  piles = [3, 6, 7, 11]   h = 8 hours
  lo=1, hi=11 (max pile = maximum needed speed)

  Can she eat with speed=6?
    hours = ceil(3/6)+ceil(6/6)+ceil(7/6)+ceil(11/6) = 1+1+2+2 = 6 ≤ 8 ✓
    → hi = 6
  Can she eat with speed=3?
    hours = 1+2+3+4 = 10 > 8 ✗
    → lo = 4
  speed=5: hours=1+2+2+3=8 ≤ 8 → hi=5
  speed=4: hours=1+2+2+3=8 ≤ 8 → hi=4
  lo==hi=4 → answer=4 ✓
```

```python
import math

def min_eating_speed(piles: list[int], h: int) -> int:
    def can_finish(speed: int) -> bool:
        """Can Koko eat all piles at `speed` bananas/hour within h hours?"""
        return sum(math.ceil(pile / speed) for pile in piles) <= h

    lo, hi = 1, max(piles)   # speed range: at least 1, at most max pile
    while lo < hi:
        mid = (lo + hi) // 2
        if can_finish(mid):
            hi = mid          # mid works; try to minimize further
        else:
            lo = mid + 1      # mid too slow; must increase
    return lo
```

### 3.3 Find Minimum in Rotated Sorted Array
*"Binary search for the inflection point (minimum = first element of right segment)"*

```
[3, 4, 5, 1, 2]:  minimum = 1 (at index 3, start of the unsorted right segment)

      ╭──────╮         ← sorted left segment (rotated away from front)
3  4  5  1  2
            ╰──╮       ← minimum is at the start of the "drop"

At any mid:
  If nums[mid] > nums[hi]:
    → minimum is in the RIGHT half (rotation happened on left side)
    → lo = mid + 1
  Else:
    → minimum is in LEFT half (including mid)
    → hi = mid

[3,4,5,1,2]:  lo=0,hi=4, mid=2: arr[2]=5>arr[4]=2 → lo=3
              lo=3,hi=4, mid=3: arr[3]=1<=arr[4]=2 → hi=3
              lo==hi=3 → minimum=arr[3]=1  ✓
```

```python
def find_min_rotated(nums: list[int]) -> int:
    lo, hi = 0, len(nums) - 1

    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]:
            # Minimum is in the right half (mid is in the rotated/left segment)
            lo = mid + 1
        else:
            # Minimum is in the left half (including mid)
            hi = mid

    return nums[lo]   # lo == hi: found the minimum
```

### 3.4 Median of Two Sorted Arrays (Binary Search on Partition)
*"Find the right partition point that divides both arrays evenly"*

```
nums1 = [1, 3]    nums2 = [2]   expected median = 2

Goal: find a partition point in each array such that:
  - left partition has (m+n+1)//2 elements total
  - max(left partition) ≤ min(right partition)

nums1 partition at px=1: left=[1], right=[3]   L1=1, R1=3
nums2 partition at py=0: left=[],  right=[2]   L2=-∞, R2=2

Check: L1=1 ≤ R2=2? YES ✓
       L2=-∞ ≤ R1=3? YES ✓
Total length odd → median = max(L1, L2) = max(1, -∞) = 1? No wait...

For odd total: median = max(left side) = max(max(L1), max(L2))
              = max(1, -∞) = 1... but expected is 2!

Let's try px=1 from nums1 (shorter), binary search px from [0..len(nums1)]:
  mid=1: py=(3//2)-1=0  → L1=1, L2=-∞, R1=3, R2=2
         1<=2 and -∞<=3 → valid!  median=max(1,-∞)=1? 

Hmm, let me recalculate: nums1=[1,3], nums2=[2], total=3(odd)
half = (3+1)//2 = 2
px=1: py=half-px=1  L1=nums1[0]=1, L2=nums2[0]=2, R1=nums1[1]=3, R2=inf
  L1=1 <= R2=∞ ✓, L2=2 <= R1=3 ✓ → median = max(L1,L2)=max(1,2)=2 ✓
```

```python
def find_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:
    # Ensure nums1 is the shorter array (binary search on shorter one)
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1

    m, n = len(nums1), len(nums2)
    half = (m + n + 1) // 2     # elements in the left partition

    lo, hi = 0, m               # binary search on partition of nums1

    while lo <= hi:
        px = (lo + hi) // 2     # partition in nums1
        py = half - px          # partition in nums2

        # Values just left and right of each partition
        L1 = nums1[px-1] if px > 0 else float('-inf')
        L2 = nums2[py-1] if py > 0 else float('-inf')
        R1 = nums1[px]   if px < m else float('inf')
        R2 = nums2[py]   if py < n else float('inf')

        if L1 <= R2 and L2 <= R1:
            # Found the correct partition
            if (m + n) % 2 == 1:
                return float(max(L1, L2))    # odd total: median is max of left side
            else:
                return (max(L1, L2) + min(R1, R2)) / 2  # even: average of middle 2
        elif L1 > R2:
            hi = px - 1    # too many elements from nums1 on left → move partition left
        else:
            lo = px + 1    # too few elements from nums1 on left → move partition right
```

---

## 4. When to Use Binary Search

```
The GOLDEN RULE: Binary search applies when:
  "If X is feasible, is X+1 also feasible?" → YES → search for min X
  "If X is too large, is X-1 also too large?" → YES → search for max X

It's NOT just for sorted arrays! Look for this hidden monotone property.

Problem checklist:
  ✓ "Find target in sorted array"            → Template 1
  ✓ "First position where condition is true" → Template 2 (lower bound)
  ✓ "Minimum X that works"                   → Template 2 on answer space
  ✓ "Maximum X that works"                   → Template 3 on answer space
  ✓ "Rotated array search"                   → Modified Template 1
```

---

## 5. Common Pitfalls & Debugging Tips

```python
# Pitfall 1: Wrong boundary for "find leftmost"
lo, hi = 0, len(nums)    # CORRECT for lower_bound: hi can be len(nums)
lo, hi = 0, len(nums)-1  # CORRECT for exact search: hi is last valid index

# Pitfall 2: Infinite loop
while lo < hi:
    mid = (lo + hi) // 2
    hi = mid            # Safe: hi strictly decreases when lo < hi
    # BUT: if you do lo = mid without lo < hi check, lo might not advance!

# Pitfall 3: Mid calculation (matters in Java/C, not Python, but good habit)
mid = lo + (hi - lo) // 2   # avoids overflow in languages where (lo+hi) can overflow

# Pitfall 4: Forgetting to handle empty array
if not nums:
    return -1

# Pitfall 5: Wrong feasibility function for answer binary search
def feasible(capacity):
    days = 1
    current = 0
    for w in weights:
        if w > capacity:
            return False    # single item too heavy
        if current + w > capacity:
            days += 1
            current = w
        else:
            current += w
    return days <= D
```

---

## 6. Python's bisect Module

```python
import bisect

arr = [1, 2, 4, 4, 6]

# bisect_left: first position where target can be inserted (leftmost)
bisect.bisect_left(arr, 4)   # → 2  (index of first 4)

# bisect_right: position AFTER all occurrences of target
bisect.bisect_right(arr, 4)  # → 4  (index of 6)

# These are equivalent to lower_bound and upper_bound respectively!

# Practical use: count occurrences
def count_occurrences(arr, target):
    return bisect.bisect_right(arr, target) - bisect.bisect_left(arr, target)

count_occurrences(arr, 4)    # → 2  (two 4s in the array)
```

---

## 7. Pattern Recognition Guide

| Problem says...                           | Template | Key                            |
|-------------------------------------------|----------|--------------------------------|
| Find exact value in sorted array          | 1        | `lo<=hi`, return when ==       |
| First occurrence of target                | 2        | `lo<hi`, keep mid when valid   |
| Last occurrence of target                 | 3        | `upper_bound - 1`              |
| Find insertion position                   | 2        | `lo<hi`, `bisect_left`         |
| Min speed/capacity/days (monotone)        | 2        | Answer space binary search     |
| Max amount feasible (monotone)            | 3        | Answer space binary search     |
| Search in rotated sorted array            | Modified | Check which half is sorted     |
| Find minimum in rotated array             | Modified | Compare mid to hi              |
| Peak element (neither neighbor is larger) | Modified | Move toward the rising side    |
| Median of two sorted arrays               | Partition| Binary search partition point  |

---

## 8. Must-Know Problems (Binary Search)

| #   | Problem                                | Pattern                      | Difficulty |
|-----|----------------------------------------|------------------------------|-----------|
| P7  | Find Min in Rotated Sorted Array       | BS on inflection point       | Medium    |
| P8  | Search in Rotated Sorted Array         | Modified BS with half-check  | Medium    |
| 149 | Binary Search (classic)                | Template 1                   | Easy      |
| 150 | First Bad Version                      | Template 2 (lower bound)     | Easy      |
| 151 | Search a 2D Matrix                     | BS on flattened matrix        | Medium    |
| 152 | Koko Eating Bananas                    | BS on answer space           | Medium    |
| 153 | Find Minimum in Rotated Array          | Modified BS                  | Medium    |
| 154 | Median of Two Sorted Arrays            | BS on partition point        | Hard      |
| 155 | Time Based Key-Value Store             | BS on timestamps             | Medium    |
| 159 | Capacity to Ship Packages in D Days   | BS on answer space           | Medium    |
| 160 | Split Array Largest Sum                | BS on answer (max-min)       | Hard      |
| 161 | Aggressive Cows / Painter Partition    | BS on answer                 | Hard      |
