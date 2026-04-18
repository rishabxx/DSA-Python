# 🪟 Sliding Window & Two Pointers — Complete Theory Guide

---

## 1. Sliding Window

A sliding window maintains a **contiguous subarray or substring** and slides
it across the data **without starting over from scratch** each time.

```
Instead of checking every subarray independently (O(n²) or worse),
we MAINTAIN the current subarray's state and UPDATE it incrementally:
  → Add the new right element
  → Remove the old left element
  Each element is added AND removed exactly ONCE → O(n) total.

Fixed-size window (k=3):
  nums = [a, b, c, d, e, f, g]
          └──┘              → initial window [a,b,c]
             └──┘           → slide: remove a, add d
                └──┘        → slide: remove b, add e
  Each slide: O(1) update instead of O(k) recalculation

Variable-size window (condition-based):
  ← shrink (move left)     expand (move right) →
  [left ─────────────────────────────────── right]
  Expand right when valid. Shrink left when violated.
```

---

## 2. Templates

### Template A: Fixed-Size Window
```python
def fixed_window(nums: list[int], k: int) -> int:
    """Maximum sum of any subarray of size k. O(n) time."""
    # Build the initial window
    window_sum = sum(nums[:k])
    best = window_sum

    # Slide: add right element, remove left element
    for i in range(k, len(nums)):
        window_sum += nums[i]        # add incoming element (new right)
        window_sum -= nums[i - k]    # remove outgoing element (old left)
        best = max(best, window_sum)

    return best

# The key insight: nums[i-k] is exactly the element that LEFT the window
# when we moved it from [i-k..i-1] to [i-k+1..i]
```

### Template B: Variable-Size Window (Binary Invalid)
```python
def variable_window(s: str, condition_param) -> int:
    """Find longest valid window. O(n) time."""
    left = 0
    window = {}   # track current window state (Counter or dict)
    result = 0

    for right in range(len(s)):
        # EXPAND: add s[right] to window
        window[s[right]] = window.get(s[right], 0) + 1

        # SHRINK: while window violates the condition, remove s[left]
        while is_invalid(window, condition_param):
            window[s[left]] -= 1
            if window[s[left]] == 0:
                del window[s[left]]
            left += 1

        # RECORD: window [left..right] is currently valid
        result = max(result, right - left + 1)

    return result

# This template works for: "at most k distinct chars", "no repeats",
# "sum ≤ limit", "at most k zeros allowed", etc.
```

### Template C: Minimum Valid Window (Hard)
```python
def min_window(s: str, target_condition) -> int:
    """Find SHORTEST valid window. O(n) time."""
    left = 0
    best = float('inf')
    # ... setup window state ...

    for right in range(len(s)):
        # EXPAND: add s[right]

        # The inner WHILE loop runs when window IS VALID
        # (opposite of Template B which shrinks when INVALID)
        while window_is_valid():
            best = min(best, right - left + 1)  # record BEFORE shrinking
            # SHRINK: remove s[left]
            left += 1

    return best  # or -1 / "" if never valid
```

---

## 3. Key Sliding Window Problems (Deep Dives)

### 3.1 Longest Substring Without Repeating Characters

```
s = "a b c a b c b b"
     0 1 2 3 4 5 6 7

Use char_index dict: maps each char to its MOST RECENT index seen.
When duplicate found: jump left to ONE PAST the previous occurrence.

Critical trick: left = max(left, prev+1)
  WITHOUT max: left could jump BACKWARD → incorrectly includes old duplicates!
  Example: "abba" — when we see the second 'a' (idx 3):
    prev occurrence of 'a' = 0  →  left = max(2, 0+1) = 2  ✓ (not 1!)

right=0 ch=a: {a:0}          window=[0..0]  best=1
right=1 ch=b: {a:0,b:1}      window=[0..1]  best=2
right=2 ch=c: {c:2}          window=[0..2]  best=3
right=3 ch=a: last=0, left=max(0,1)=1       window=[1..3]="bca"  best=3
right=4 ch=b: last=1, left=max(1,2)=2       window=[2..4]="cab"  best=3
right=5 ch=c: last=2, left=max(2,3)=3       window=[3..5]="abc"  best=3
right=6 ch=b: last=4, left=max(3,5)=5       window=[5..6]="cb"   best=3
right=7 ch=b: last=6, left=max(5,7)=7       window=[7..7]="b"    best=3

Answer=3  ✓  (Time: O(n), Space: O(min(n, charset)))
```

```python
def length_of_longest_substring(s: str) -> int:
    char_index = {}
    left = 0
    best = 0
    for right, ch in enumerate(s):
        if ch in char_index and char_index[ch] >= left:
            left = char_index[ch] + 1   # jump left PAST the previous occurrence
        char_index[ch] = right
        best = max(best, right - left + 1)
    return best
```

### 3.2 Minimum Window Substring

```
s = "ADOBECODEBANC"    t = "ABC"
need = {A:1, B:1, C:1}   required=3 distinct chars

Key counters:
  have = how many distinct characters in window are FULLY satisfied
  (freq[ch] >= need[ch] counts as satisfied)

EXPAND right until have==required → valid window found
SHRINK left (while still valid) to minimize window length

Step-by-step:
  Expand to r=5 "ADOBEC": A=1✓, B=1✓, C=1✓ → have=3 → VALID!
    → Record "ADOBEC" (len=6)
    → Shrink: remove A: freq[A]=0 < need[A]=1 → have=2 → stop. left=1.
  Continue expanding...
  r=12 "ODEBANC" + previous... Eventually find:
    window s[9..12]="BANC" → have=3 → Record (len=4) ← NEW BEST!
    Shrink: remove B → have=2 → stop.

Final answer: "BANC"  ✓   Time: O(|s|+|t|)
```

### 3.3 Longest Repeating Character Replacement (hard)
*"At most k replacements. Insight: max_freq + k defines window validity."*

```
s="AABABBA", k=1

Key insight: window [l..r] is valid if:
  (window_length - max_freq_in_window) <= k
  "min replacements needed" = window_length - max_freq

We DON'T actually need to track ALL freq — just the running `max_freq`.
When window becomes invalid, shrink left.

s = A A B A B B A    k=1
    0 1 2 3 4 5 6

r=0: max_f=1, window=1, 1-1=0≤1 valid
r=1: max_f=2, window=2, 2-2=0≤1 valid
r=2: max_f=2, window=3, 3-2=1≤1 valid
r=3: max_f=3, window=4, 4-3=1≤1 valid
r=4: window=5, 5-3=2>1 → shrink left:
     remove A at 0: freq[A]=2, max_f stays 3, window=4, 4-3=1≤1 valid
r=5: max_f=3, window=5, 5-3=2>1 → shrink:
     remove A at 1: window=4, freq[A]=1, max_f stays...
...
Best window = 4 ("ABBA" then replace one A→B or B→A)

SUBTLE: after shrinking, max_f might be stale (not re-computed).
This is OK! A stale (too high) max_f just means we never shrink more than
needed. If max_f is actually lower, the window can't grow either — harmless.
```

```python
def character_replacement(s: str, k: int) -> int:
    freq = {}
    left = 0
    max_freq = 0    # running max frequency of any single char in window
    best = 0

    for right, ch in enumerate(s):
        freq[ch] = freq.get(ch, 0) + 1
        max_freq = max(max_freq, freq[ch])   # update max freq

        # Window validity check: if replacements needed > k, shrink
        window_len = right - left + 1
        if window_len - max_freq > k:
            # Shrink: remove leftmost character
            freq[s[left]] -= 1
            left += 1
            # Note: max_freq deliberately NOT updated here (stale is safe)

        best = max(best, right - left + 1)

    return best
```

### 3.4 Maximum Consecutive Ones III (k Zeros Budget)
```
nums = [1,1,1,0,0,0,1,1,1,1,0]   k=2

Variable window: allow at most k zeros inside [left..right].
When zeros > k, shrink from left.

Maintain: zeros_in_window counter.

right=0..2: all 1s, zeros=0
right=3: 0s→zeros=1 ≤ 2 ✓
right=4: 0s→zeros=2 ≤ 2 ✓
right=5: 0s→zeros=3 > 2 → shrink!
  Remove nums[0]=1: zeros stays 3, left=1.
  Remove nums[1]=1: zeros stays 3, left=2.
  Remove nums[2]=1: zeros stays 3, left=3.
  Remove nums[3]=0: zeros=2 ≤ 2 ✓, left=4.
right=6..10: continue...

Max window: [5..10] = 6 ← answer!
```

---

## 4. Two Pointers

Two pointers give O(n) solutions to problems that naively need O(n²).
The trick: **use sorted order or a monotone property to safely advance pointers**.

### Types of Two-Pointer Patterns:

```
Type 1: CONVERGE INWARD (opposite ends of sorted array)
  Sorted: [-3, -1, 0, 1, 2, 4]
           ↑                 ↑
          lo                hi
  sum too small → lo++  (need bigger)
  sum too big   → hi--  (need smaller)
  sum == 0 → FOUND

Type 2: SAME DIRECTION (fast/slow for duplicates, cycles)
  slow →    ← marks write position or "last valid"
  fast →→   ← scanner
  Used for: remove duplicates in-place, move zeros, detect cycle

Type 3: TWO ARRAYS (merge, pair from two sorted arrays)
  arr1[i] → and arr2[j] → independently advancing
  Used for: merge sorted arrays, K smallest pairs
```

---

## 5. Two Pointer Deep Dives

### 5.1 Container with Most Water
```
heights = [1, 8, 6, 2, 5, 4, 8, 3, 7]
           0  1  2  3  4  5  6  7  8

Area = min(h[l], h[r]) × (r - l)

Start: l=0, r=8. area=min(1,7)×8=8
  h[l]=1 < h[r]=7 → l++ (can't gain by moving r; min is already h[l])
l=1, r=8. area=min(8,7)×7=49 ← NEW BEST
  h[r]=7 < h[l]=8 → r--
l=1, r=7. area=min(8,3)×6=18
  h[r]=3 < h[l]=8 → r--
l=1, r=6. area=min(8,8)×5=40
  Equal → move either (say r--) r--
...
Answer=49  ✓

WHY greedy (move the shorter side) is correct:
  Moving the shorter side CAN possibly improve min(h[l],h[r]).
  Moving the taller side CANNOT (min stays bounded by shorter side,
  AND width decreases → area can only decrease or stay same).
```

```python
def max_area(height: list[int]) -> int:
    lo, hi = 0, len(height) - 1
    best = 0
    while lo < hi:
        h = min(height[lo], height[hi])
        best = max(best, h * (hi - lo))
        if height[lo] < height[hi]:
            lo += 1    # shorter side might improve by moving inward
        else:
            hi -= 1
    return best
```

### 5.2 3Sum (Sort + Fix + Two Pointers)
```
nums = [-4, -1, -1, 0, 1, 2]   (sorted)

Fix nums[i] as first element.
Two-pointer for pairs in nums[i+1..n-1] summing to -nums[i].

Key: skip duplicate outer elements and inner elements to avoid duplicate triplets.

i=1: nums[1]=-1, find pairs summing to 1.
  l=2, r=5: -1+2=1 ✓ → triplet [-1,-1,2]
    skip dup l: nums[3]=0≠-1 → l=3
    skip dup r: nums[4]=1≠2  → r=4
    advance: l=4, r=3 → stop.
  l=3, r=4: 0+1=1 ✓ → triplet [-1,0,1]
    advance: l=4, r=3 → stop.
```

### 5.3 Remove Duplicates In-Place (Slow-Fast Pointers)
```
nums = [1, 1, 2, 3, 3, 3, 4]

slow: marks the END of the "unique" prefix being built
fast: scans forward looking for new unique values

slow=0, fast=1: nums[1]=1 == nums[slow=0]=1 → skip (dup)
slow=0, fast=2: nums[2]=2 ≠ nums[0]=1 → write: nums[slow+1]=2; slow=1
slow=1, fast=3: nums[3]=3 ≠ nums[1]=2 → write: nums[2]=3; slow=2
slow=2, fast=4: 3==3 → skip
slow=2, fast=5: 3==3 → skip
slow=2, fast=6: nums[6]=4 ≠ 3 → write: nums[3]=4; slow=3

Result: [1,2,3,4,...] with len=slow+1=4  ✓
```

```python
def remove_duplicates(nums: list[int]) -> int:
    if not nums: return 0
    slow = 0   # next write position; nums[0..slow] is the unique prefix

    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:    # found a new unique element
            slow += 1
            nums[slow] = nums[fast]     # write it into the unique prefix

    return slow + 1   # length of unique prefix
```

---

## 6. Sliding Window vs Two Pointers

```
╔══════════════════════════════╦══════════════════════════════╗
║ SLIDING WINDOW               ║ TWO POINTERS                 ║
╠══════════════════════════════╬══════════════════════════════╣
║ One contiguous segment       ║ Two separate positions        ║
║ Tracks window state (dict)   ║ Compare/compute pairs        ║
║ Left and right both advance  ║ Pointers converge or diverge ║
║ String/array substrings      ║ Usually needs SORTED input   ║
║ Examples: substr, subarray   ║ Examples: pair sum, triplets ║
╠══════════════════════════════╬══════════════════════════════╣
║ When window grows →right ✓   ║ When sum too small: lo++ ✓   ║
║ When invalid → shrink left ✓ ║ When sum too big: hi-- ✓     ║
╚══════════════════════════════╩══════════════════════════════╝

They combine in: 3Sum (outer pointer = fix, inner window = two pointers)
Both give O(n) or O(n²) with one guaranteed dimension eliminated.
```

---

## 7. Complexity Reference

| Pattern                  | Time   | Space            | Notes                              |
|--------------------------|--------|------------------|------------------------------------|
| Fixed window             | O(n)   | O(k) for window  | k = window size                    |
| Variable window          | O(n)   | O(charset)       | Each element added/removed once    |
| Two pointers (converge)  | O(n)   | O(1)             | Requires sorted array              |
| Two pointers (same dir)  | O(n)   | O(1)             | Slow-fast pattern                  |

---

## 8. Pattern Recognition Guide

| Problem says...                              | Think...                               |
|----------------------------------------------|----------------------------------------|
| Maximum/minimum subarray of fixed size k     | Fixed sliding window                   |
| Longest substring/subarray with condition    | Variable sliding window (expand+shrink)|
| Minimum window covering something            | Min-window template (shrink when valid)|
| Count subarrays with AT MOST k bad elements  | Variable window (binary condition)     |
| Find pair summing to target (sorted array)   | Two pointers (converge)                |
| 3Sum / 4Sum                                  | Sort + fix outer + two pointers inner  |
| Remove duplicates / move zeros in-place      | Slow-fast two pointers                 |
| Maximize area, container, trap rain          | Two pointers + greedy height choice    |

---

## 9. Must-Know Problems

| #   | Problem                               | Pattern                       | Difficulty |
|-----|---------------------------------------|-------------------------------|-----------|
| 23  | Longest Substring No Repeat           | Variable window + char_index  | Medium    |
| 24  | Longest Repeating Char Replace        | Variable window + max_freq    | Medium    |
| 25  | Minimum Window Substring              | Min-window template           | Hard      |
| P11 | Container with Most Water             | Two pointers, greedy          | Medium    |
| P15 | 3Sum                                  | Sort + fix + two pointers     | Medium    |
| 163 | Max Consecutive Ones III              | Variable window (zeros budget)| Medium    |
| 161 | Permutation in String                 | Fixed window + match counter  | Medium    |
| 164 | Subarray Product Less Than K          | Variable window               | Medium    |
| 175 | Boats to Save People                  | Sort + greedy two pointers    | Medium    |
| 176 | Fruit Into Baskets                    | Variable window (≤2 distinct) | Medium    |
