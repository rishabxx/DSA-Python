"""
Problem 5: Maximum Subarray (Kadane's Algorithm)
Difficulty: Medium
Topic: Arrays, Dynamic Programming / Greedy
LeetCode: #53

═══════════════════════════════════════════════════════════════
PROBLEM STATEMENT
═══════════════════════════════════════════════════════════════
Find the contiguous subarray (containing at least one element)
with the largest sum and return its sum.

A SUBARRAY is a CONTIGUOUS portion of the array (no skipping elements).
  [−2, 1, −3, 4, −1, 2, 1, −5, 4]
   The subarray [4, −1, 2, 1] sums to 6 → answer is 6.

Constraints:
  - 1 ≤ nums.length ≤ 10⁵
  - −10⁴ ≤ nums[i] ≤ 10⁴
  - Must include at least ONE element (can't return 0 for all-negative arrays)

═══════════════════════════════════════════════════════════════
APPROACH: Kadane's Algorithm  O(n) time, O(1) space
═══════════════════════════════════════════════════════════════

KEY INSIGHT: At each position, make a greedy local decision:
  "Should I START a new subarray here, or EXTEND the previous one?"

  current = max(num, current + num)
            ↑ start fresh    ↑ extend previous

  When is starting fresh better?
    → When current + num < num  →  current < 0
    → A NEGATIVE running sum HURTS any future subarray; drop it!

  When is extending better?
    → When current ≥ 0 (current prefix adds value)

This works because:
  - We never "miss" the optimal subarray: when we reach its left boundary,
    current will be ≤ 0 (otherwise extending would have been better and
    that extended sum would be tracked in best).
  - The optimal subarray's contribution accumulates naturally in current.

═══════════════════════════════════════════════════════════════
VISUAL TRACE
═══════════════════════════════════════════════════════════════

Array: [−2,  1, −3,  4, −1,  2,  1, −5,  4]

        ─────────────────────────────────────────
Index:   0   1   2   3   4   5   6   7   8
num:    −2   1  −3   4  −1   2   1  −5   4

i=0: current = −2  (first element, initialized)      best = −2
i=1: max(1, −2+1=−1) = 1  ← start fresh at 1        best = 1
     (dropping the −2 prefix; it only hurts)
i=2: max(−3, 1+−3=−2) = −2  ← extend (−2 > −3)      best = 1
i=3: max(4, −2+4=2) = 4    ← start fresh at 4        best = 4
     (−2 running sum is negative, drop it!)
i=4: max(−1, 4+−1=3) = 3   ← extend                  best = 4
i=5: max(2, 3+2=5) = 5     ← extend                  best = 5
i=6: max(1, 5+1=6) = 6     ← extend                  best = 6 ← ANSWER
i=7: max(−5, 6+−5=1) = 1   ← extend (1 > −5)         best = 6
i=8: max(4, 1+4=5) = 5     ← extend                  best = 6

Answer = 6  (subarray [4, −1, 2, 1] at indices 3..6)

─────────────────────────────────────────────────────────────
All-negative: [−5, −3, −1]   → answer must be −1 (not 0!)
i=0: current = best = −5
i=1: max(−3, −5+−3=−8) = −3  → best = −3  (start fresh)
i=2: max(−1, −3+−1=−4) = −1  → best = −1  (start fresh)
Answer = −1  ✓  (can't skip all — must pick at least one element)

This is why we initialize current = best = nums[0] (not 0!):
  Using 0 would give wrong answer for all-negative arrays.
"""

def max_subarray(nums: list[int]) -> int:
    # Initialize with the first element.
    # We can't use 0 as default because all elements might be negative.
    current = best = nums[0]

    # Start from index 1 (we already used nums[0] for initialization)
    for num in nums[1:]:
        # Greedy decision:
        # If current is negative, adding it to num makes num smaller → start fresh.
        # If current is positive, it boosts num → keep extending.
        current = max(num, current + num)

        # Track the global maximum across all subarrays seen so far.
        best = max(best, current)

    return best


# ── Bonus: Return the actual subarray (not just its sum) ──────────────────────
def max_subarray_with_indices(nums: list[int]) -> tuple[int, list[int]]:
    """
    Same algorithm but also tracks WHERE the optimal subarray is.
    Uses three index pointers:
      temp_start: where the CURRENT subarray begins
      start, end: where the BEST subarray begins and ends
    """
    best_sum = current = nums[0]
    start = end = 0      # indices of the best subarray found so far
    temp_start  = 0      # index where the current (running) subarray started

    for i, num in enumerate(nums[1:], start=1):
        if num > current + num:
            # Starting fresh is better → reset current subarray to start here
            current = num
            temp_start = i      # new subarray starts at this index
        else:
            # Extend the current subarray
            current += num

        if current > best_sum:
            best_sum = current
            start = temp_start  # best starts where current subarray started
            end   = i           # best ends right here

    return best_sum, nums[start : end + 1]   # +1 because slicing is exclusive


# ── Tests ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # Classic Kadane's example
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6

    # Single element
    assert max_subarray([1]) == 1

    # All positive: entire array
    assert max_subarray([5, 4, -1, 7, 8]) == 23

    # All negative: pick the least negative
    assert max_subarray([-1, -2, -3]) == -1   # not 0!

    # All same value
    assert max_subarray([3, 3, 3]) == 9

    # Large dip in middle
    assert max_subarray([1, 2, -100, 3, 4]) == 7

    # With-indices version
    s, sub = max_subarray_with_indices([-2, 1, -3, 4, -1, 2, 1, -5, 4])
    assert s == 6 and sub == [4, -1, 2, 1], f"Got sum={s}, subarray={sub}"

    s2, sub2 = max_subarray_with_indices([5, 4, -1, 7, 8])
    assert s2 == 23 and sub2 == [5, 4, -1, 7, 8]

    print("✅ All tests passed!")
